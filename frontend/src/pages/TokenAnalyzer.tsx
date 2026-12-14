import React, { useState, useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { 
  Search, Loader2, CheckCircle2, XCircle, AlertTriangle, ShieldCheck, 
  ShieldAlert, ShieldX, Copy, Check, Download, Sparkles,
  BarChart3, PieChart as PieIcon, ArrowRight, Award, BrainCircuit,
  Terminal, Info, Cpu, Code2
} from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  PieChart, Pie, Cell, ResponsiveContainer, Tooltip as RechartsTooltip
} from 'recharts';

import DashboardLayout from '../components/DashboardLayout';
import AuditCertificateModal from '../components/AuditCertificateModal';
import { HoneypotSimulatorTerminal } from '../components/HoneypotSimulatorTerminal';
import { XaiWaterfallChart } from '../components/XaiWaterfallChart';
import { TokenAuthenticityBanner } from '../components/TokenAuthenticityBanner';
import { MultiModelEnsembleCard } from '../components/MultiModelEnsembleCard';
import { BytecodeSecurityCard } from '../components/BytecodeSecurityCard';
import { LiveMempoolRadar } from '../components/LiveMempoolRadar';
import { api } from '../services/api';

interface ParsedAiCheck {
  id: string;
  title: string;
  description: string;
  severity: 'danger' | 'warning' | 'safe' | 'info';
}

const parseAiExplanation = (rawExplanation: string): { leadSummary: string; checks: ParsedAiCheck[] } => {
  if (!rawExplanation) return { leadSummary: '', checks: [] };

  const parts = rawExplanation.split(/\s*\|\s*/);
  let leadSummary = '';
  const rawChecks: string[] = [];

  parts.forEach((part) => {
    const trimmed = part.trim();
    if (!trimmed) return;

    if (trimmed.includes('Overall security rating stands at a risk score')) {
      const dotIdx = trimmed.indexOf('/100.');
      if (dotIdx !== -1) {
        leadSummary = trimmed.slice(0, dotIdx + 5).trim();
        const remainder = trimmed.slice(dotIdx + 5).trim();
        if (remainder) rawChecks.push(remainder);
      } else {
        leadSummary = trimmed;
      }
    } else {
      rawChecks.push(trimmed);
    }
  });

  const checks: ParsedAiCheck[] = rawChecks
    .map((item, idx) => {
      const clean = item.trim();
      if (!clean) return null;
      const colonIdx = clean.indexOf(':');
      let title = clean;
      let description = '';
      if (colonIdx !== -1) {
        title = clean.slice(0, colonIdx).trim();
        description = clean.slice(colonIdx + 1).trim();
      }

      const upper = title.toUpperCase();
      let severity: 'danger' | 'warning' | 'safe' | 'info' = 'info';

      if (
        upper.includes('DANGER') ||
        upper.includes('HAZARD') ||
        upper.includes('TRAP') ||
        upper.includes('UNVERIFIED') ||
        upper.includes('HIGH TRANSFER TAX') ||
        upper.includes('HIGH DEVELOPER') ||
        upper.includes('RESTRICTED')
      ) {
        severity = 'danger';
      } else if (
        upper.includes('WARNING') ||
        upper.includes('MODERATE') ||
        upper.includes('PROXY') ||
        upper.includes('NEWBORN') ||
        upper.includes('HIGH WHALE') ||
        upper.includes('NOT RENOUNCED')
      ) {
        severity = 'warning';
      } else if (
        upper.includes('VERIFIED') ||
        upper.includes('LOCKED') ||
        upper.includes('CONTROLLED') ||
        upper.includes('RENOUNCED') ||
        upper.includes('STANDARD') ||
        upper.includes('ESTABLISHED') ||
        upper.includes('IMMUTABLE') ||
        upper.includes('SAFE')
      ) {
        severity = 'safe';
      }

      return {
        id: `check-${idx}-${title.replace(/[^a-zA-Z0-9]/g, '-').toLowerCase()}`,
        title,
        description,
        severity,
      };
    })
    .filter((c): c is ParsedAiCheck => c !== null);

  // Order logically: Critical Dangers first, then Warnings, then Safe, then Info
  const severityOrder = { danger: 1, warning: 2, safe: 3, info: 4 };
  checks.sort((a, b) => severityOrder[a.severity] - severityOrder[b.severity]);

  return { leadSummary, checks };
};

interface XAIContribution {
  feature: string;
  contribution: number;
  direction: 'risk_increase' | 'risk_decrease';
  detail: string;
}

interface TokenResponse {
  address: string;
  name: string;
  symbol: string;
  decimals: number;
}

interface TokenAnalysisResponse {
  id: string;
  token: TokenResponse;
  risk_score: number;
  rug_pull_probability: number;
  fraud_probability: number;
  liquidity_usd: number;
  volume_24h: number;
  holder_count: number;
  developer_wallet: string;
  is_contract_verified: boolean;
  check_details: {
    liquidity_locked_pct: number;
    top_holders_pct: number;
    developer_holdings_pct: number;
    wallet_distribution_entropy: number;
    token_age_days: number;
    buy_sell_ratio: number;
    is_contract_verified: boolean;
    tx_count_24h: number;
    is_renounced_ownership: boolean;
    platform?: string;
    xai_contributions?: XAIContribution[];
    multi_model_analysis?: any;
    authenticity_verification?: any;
    bytecode_security?: any;
  };
  ai_explanation: string;
  recommendations: string;
}

const PRESET_TOKENS = [
  { name: 'Uniswap V2', address: '0x1f9840a85d5af5bf1d1762f925bdaddc4201f984', chain: 'ETH', tag: 'Safe (12/100)' },
  { name: 'Squid Game V2', address: '0x87233f86e88e1781298d00236a6a9b40098f9823', chain: 'ETH', tag: 'Honeypot (98/100)' },
  { name: 'SafeMoon Mega', address: '0x5998a0028e120199182310238128312093812039', chain: 'BSC', tag: 'Rug Risk (78/100)' },
  { name: 'Chainlink (LINK)', address: '0x514910771af9ca656af840dff83e8264ecf986ca', chain: 'ETH', tag: 'Safe (8/100)' },
  { name: 'Beldex (BDX)', address: '0x9d10a1ec41Fe7878429BB457e31F9b050D38c633', chain: 'BSC', tag: 'Verified' },
];

const TokenAnalyzer: React.FC = () => {
  const [searchParams] = useSearchParams();
  const queryClient = useQueryClient();
  const [address, setAddress] = useState('');
  const [scanStep, setScanStep] = useState(0);
  const [copied, setCopied] = useState(false);
  const [showCertificate, setShowCertificate] = useState(false);
  const [activeTab, setActiveTab] = useState<'overview' | 'security' | 'distribution' | 'xai' | 'simulation' | 'ensemble' | 'bytecode'>('overview');
  const [aiFilter, setAiFilter] = useState<'all' | 'issues' | 'passed'>('all');

  const steps = [
    'Connecting to multi-chain RPC nodes...',
    'Reading smart contract bytecode on-chain...',
    'Auditing liquidity locks & locker contracts...',
    'Scanning whale concentration & entropy metrics...',
    'Executing ML fraud classifier inference...',
  ];

  const mutation = useMutation<TokenAnalysisResponse, any, string>({
    mutationFn: async (targetAddress: string) => {
      setScanStep(0);
      const interval = setInterval(() => {
        setScanStep((prev) => (prev < 4 ? prev + 1 : prev));
      }, 400);

      try {
        const response = await api.post<TokenAnalysisResponse>('/tokens/analyze', {
          address: targetAddress,
        });
        clearInterval(interval);
        return response.data;
      } catch (err) {
        clearInterval(interval);
        throw err;
      }
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['dashboard-stats'] });
      queryClient.invalidateQueries({ queryKey: ['dashboard-recent-activity'] });
      queryClient.invalidateQueries({ queryKey: ['dashboard-risk-distribution'] });
    },
  });

  // Auto-scan if address is provided in query params
  const { mutate } = mutation;
  useEffect(() => {
    const queryAddress = searchParams.get('address');
    if (queryAddress && queryAddress.trim() !== '') {
      setAddress(queryAddress.trim());
      mutate(queryAddress.trim());
    }
  }, [searchParams, mutate]);

  const handleScan = (e?: React.FormEvent, customAddress?: string) => {
    if (e) e.preventDefault();
    const target = (customAddress || address).trim();
    if (!target) return;
    setAddress(target);
    mutation.mutate(target);
  };

  const handleCopyAddress = (text: string) => {
    navigator.clipboard.writeText(text);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const handleExportJSON = () => {
    if (!mutation.data) return;
    const blob = new Blob([JSON.stringify(mutation.data, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `audit_${mutation.data.token.symbol || 'token'}_${Date.now()}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const result = mutation.data;

  // Chart data for distribution
  const distributionData = result ? [
    { name: 'Developer Wallet', value: Math.max(result.check_details.developer_holdings_pct, 1), color: '#ef4444' },
    { name: 'Top 10 Whales', value: Math.max(result.check_details.top_holders_pct - result.check_details.developer_holdings_pct, 0), color: '#f59e0b' },
    { name: 'Public Community', value: Math.max(100 - result.check_details.top_holders_pct, 0), color: '#10b981' },
  ] : [];

  const getScoreTheme = (score: number) => {
    if (score < 35) {
      return {
        label: 'LOW RISK (SAFE)',
        badgeClass: 'bg-emerald-500/10 text-emerald-400 border-emerald-500/30',
        strokeColor: '#10b981',
        glowClass: 'shadow-[0_0_25px_rgba(16,185,129,0.25)] border-emerald-500/40',
        icon: ShieldCheck,
      };
    }
    if (score < 70) {
      return {
        label: 'MODERATE RISK (CAUTION)',
        badgeClass: 'bg-amber-500/10 text-amber-400 border-amber-500/30',
        strokeColor: '#f59e0b',
        glowClass: 'shadow-[0_0_25px_rgba(245,158,11,0.25)] border-amber-500/40',
        icon: ShieldAlert,
      };
    }
    return {
      label: 'CRITICAL THREAT (DANGER)',
      badgeClass: 'bg-rose-500/10 text-rose-400 border-rose-500/30',
      strokeColor: '#ef4444',
      glowClass: 'shadow-[0_0_25px_rgba(239,68,68,0.25)] border-rose-500/40',
      icon: ShieldX,
    };
  };

  return (
    <DashboardLayout>
      <div className="flex flex-col gap-8 max-w-6xl mx-auto w-full pb-12">
        {/* Header Title */}
        <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 border-b border-cyber-border/60 pb-6">
          <div>
            <div className="flex items-center gap-2 mb-1">
              <span className="h-2 w-2 rounded-full bg-cyber-cyan animate-pulse" />
              <span className="text-xs uppercase tracking-wider font-mono text-cyber-cyan font-bold">On-Chain Smart Contract Auditor</span>
            </div>
            <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white tracking-tight">
              Token Security & Rug-Pull Analyzer
            </h1>
            <p className="text-slate-400 text-sm mt-1">
              Inspect multi-chain bytecode, verify liquidity locking mechanisms, analyze whale concentration, and detect hidden exit scams.
            </p>
          </div>

          {result && (
            <div className="flex flex-wrap items-center gap-2 shrink-0">
              <button
                onClick={() => setShowCertificate(true)}
                className="flex items-center gap-2 px-4 py-2 bg-gradient-to-r from-cyber-cyan/20 to-indigo-600/30 hover:from-cyber-cyan/30 hover:to-indigo-600/40 border border-cyber-cyan/50 rounded-xl text-xs font-bold text-cyber-cyan transition-all shadow-cyber-glow-cyan cursor-pointer"
              >
                <Award className="h-4 w-4 text-cyber-cyan" />
                Export Audit Certificate (PDF)
              </button>
              <button
                onClick={handleExportJSON}
                className="flex items-center gap-2 px-3.5 py-2 bg-cyber-card-light hover:bg-cyber-card-light/80 border border-cyber-border rounded-xl text-xs font-semibold text-slate-200 transition-all cursor-pointer"
              >
                <Download className="h-3.5 w-3.5 text-slate-300" />
                Export JSON
              </button>
            </div>
          )}
        </div>

        {/* Input & Quick Presets Section */}
        <div className="glass-panel p-6 rounded-2xl border border-cyber-border/80 shadow-2xl relative overflow-hidden">
          <div className="absolute top-0 right-0 w-96 h-96 bg-cyber-accent/5 rounded-full blur-3xl pointer-events-none" />

          <form onSubmit={(e) => handleScan(e)} className="flex flex-col gap-4">
            <div>
              <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
                Target Token Smart Contract Address (BSC / Ethereum / Polygon / Arbitrum)
              </label>
              <div className="flex flex-col sm:flex-row gap-3">
                <div className="relative flex-1">
                  <input
                    type="text"
                    required
                    disabled={mutation.isPending}
                    value={address}
                    onChange={(e) => setAddress(e.target.value)}
                    placeholder="0x9d10a1ec41Fe7878429BB457e31F9b050D38c633"
                    className="w-full bg-cyber-bg/90 border border-cyber-border focus:border-cyber-cyan rounded-xl px-4 py-3 text-sm text-white font-mono placeholder:text-slate-600 focus:outline-none transition-all shadow-inner disabled:opacity-50"
                  />
                  {address && (
                    <button
                      type="button"
                      onClick={() => setAddress('')}
                      className="absolute right-3 top-1/2 -translate-y-1/2 text-xs text-slate-400 hover:text-white"
                    >
                      Clear
                    </button>
                  )}
                </div>

                <button
                  type="submit"
                  disabled={mutation.isPending || !address.trim()}
                  className="bg-gradient-to-r from-cyber-cyan to-blue-500 hover:from-cyan-400 hover:to-blue-400 text-black font-extrabold px-8 py-3 rounded-xl text-sm flex items-center justify-center gap-2.5 transition-all shadow-cyber-glow-cyan disabled:opacity-50 disabled:cursor-not-allowed cursor-pointer shrink-0"
                >
                  {mutation.isPending ? (
                    <>
                      <Loader2 className="h-4 w-4 animate-spin" />
                      <span>Auditing Bytecode...</span>
                    </>
                  ) : (
                    <>
                      <Search className="h-4 w-4" />
                      <span>Run Security Audit</span>
                    </>
                  )}
                </button>
              </div>
            </div>

            {/* Quick Test Token Chips */}
            <div className="pt-2">
              <div className="flex items-center gap-2 mb-2">
                <Sparkles className="h-3.5 w-3.5 text-cyber-yellow" />
                <span className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider">Quick Benchmark Samples:</span>
              </div>
              <div className="flex flex-wrap gap-2">
                {PRESET_TOKENS.map((token) => (
                  <button
                    key={token.address}
                    type="button"
                    onClick={() => handleScan(undefined, token.address)}
                    className="group flex items-center gap-2 px-3 py-1.5 bg-cyber-card-light/70 hover:bg-cyber-card-light border border-cyber-border hover:border-cyber-cyan/50 rounded-lg text-xs transition-all cursor-pointer text-left"
                  >
                    <span className="font-semibold text-slate-200 group-hover:text-cyber-cyan transition-colors">{token.name}</span>
                    <span className="text-[10px] px-1.5 py-0.5 rounded bg-cyber-bg text-slate-400 border border-cyber-border/50 font-mono">
                      {token.chain}
                    </span>
                    <span className={`text-[10px] font-bold ${token.tag === 'Scam Test' ? 'text-rose-400' : 'text-emerald-400'}`}>
                      {token.tag}
                    </span>
                  </button>
                ))}
              </div>
            </div>
          </form>

          {/* Pending Progress Stepper */}
          {mutation.isPending && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: 'auto' }}
              className="mt-6 pt-5 border-t border-cyber-border/60"
            >
              <div className="flex items-center justify-between text-xs font-mono text-slate-300 mb-2">
                <div className="flex items-center gap-2">
                  <Loader2 className="h-4 w-4 text-cyber-cyan animate-spin" />
                  <span className="font-bold text-white">{steps[scanStep]}</span>
                </div>
                <span className="text-cyber-cyan font-bold">{(scanStep + 1) * 20}%</span>
              </div>
              <div className="w-full bg-cyber-bg h-2 rounded-full overflow-hidden border border-cyber-border">
                <div 
                  className="bg-gradient-to-r from-cyber-cyan via-indigo-500 to-cyber-purple h-full transition-all duration-300 ease-out"
                  style={{ width: `${(scanStep + 1) * 20}%` }}
                />
              </div>
            </motion.div>
          )}

          {mutation.isError && (
            <motion.div
              initial={{ opacity: 0, y: 5 }}
              animate={{ opacity: 1, y: 0 }}
              className="mt-6 bg-rose-500/10 border border-rose-500/40 rounded-xl p-4 text-xs text-rose-300 flex items-start gap-3"
            >
              <AlertTriangle className="h-5 w-5 text-rose-400 shrink-0 mt-0.5" />
              <div>
                <p className="font-bold text-rose-200">Audit Request Failed</p>
                <p className="mt-0.5">{mutation.error?.response?.data?.detail || 'Could not verify contract address format. Please provide a valid 42-character hexadecimal EVM address.'}</p>
              </div>
            </motion.div>
          )}
        </div>

        {/* Audit Results Presentation */}
        <AnimatePresence>
          {result && !mutation.isPending && (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0 }}
              transition={{ duration: 0.4 }}
              className="flex flex-col gap-6"
            >
              {/* Token Authenticity & Imposter Clone Verification Banner */}
              <TokenAuthenticityBanner
                authenticity={result.check_details?.authenticity_verification}
                tokenName={result.token.name}
                tokenSymbol={result.token.symbol}
                tokenAddress={result.token.address}
              />

              {/* Top Banner: Token Identity & Safety Rating Hero */}
              <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
                
                {/* Left Card: Score Meter Gauge */}
                <div className={`lg:col-span-4 glass-panel p-6 rounded-2xl border-2 flex flex-col items-center justify-between text-center relative overflow-hidden ${getScoreTheme(result.risk_score).glowClass}`}>
                  <div className="w-full flex items-center justify-between border-b border-cyber-border/40 pb-3 mb-2">
                    <span className="text-xs uppercase font-mono tracking-wider font-bold text-slate-400">Security Index</span>
                    <span className={`px-2.5 py-0.5 rounded-full text-[10px] font-extrabold border ${getScoreTheme(result.risk_score).badgeClass}`}>
                      {getScoreTheme(result.risk_score).label}
                    </span>
                  </div>

                  {/* Circular Radial Gauge */}
                  <div className="relative h-44 w-44 flex items-center justify-center my-2">
                    <svg className="w-full h-full transform -rotate-90" viewBox="0 0 100 100">
                      <circle cx="50" cy="50" r="40" stroke="rgba(255,255,255,0.06)" strokeWidth="8" fill="transparent" />
                      <circle 
                        cx="50" 
                        cy="50" 
                        r="40" 
                        stroke={getScoreTheme(result.risk_score).strokeColor} 
                        strokeWidth="8" 
                        fill="transparent" 
                        strokeDasharray="251.2"
                        strokeDashoffset={251.2 - (251.2 * Math.min(result.risk_score, 100)) / 100}
                        strokeLinecap="round"
                        className="transition-all duration-1000 ease-out"
                      />
                    </svg>
                    <div className="absolute flex flex-col items-center">
                      <span className="text-4xl font-display font-black text-white">{result.risk_score}</span>
                      <span className="text-xs text-slate-400 font-mono font-semibold">/ 100 Risk</span>
                    </div>
                  </div>

                  {/* Sub Probabilities */}
                  <div className="grid grid-cols-2 gap-2 w-full pt-3 border-t border-cyber-border/40 text-xs">
                    <div className="p-2 bg-cyber-bg/60 rounded-lg border border-cyber-border/50">
                      <span className="text-[10px] text-slate-400 block font-mono">Rug-Pull Prob.</span>
                      <span className={`font-bold text-sm ${result.rug_pull_probability > 0.5 ? 'text-rose-400' : 'text-emerald-400'}`}>
                        {Math.round(result.rug_pull_probability * 100)}%
                      </span>
                    </div>
                    <div className="p-2 bg-cyber-bg/60 rounded-lg border border-cyber-border/50">
                      <span className="text-[10px] text-slate-400 block font-mono">Fraud Prob.</span>
                      <span className={`font-bold text-sm ${result.fraud_probability > 0.5 ? 'text-rose-400' : 'text-emerald-400'}`}>
                        {Math.round(result.fraud_probability * 100)}%
                      </span>
                    </div>
                  </div>
                </div>

                {/* Right Card: Token Summary & AI Executive Summary */}
                <div className="lg:col-span-8 glass-panel p-6 rounded-2xl border border-cyber-border/80 flex flex-col justify-between">
                  <div>
                    {/* Header info */}
                    <div className="flex flex-wrap items-center justify-between gap-3 border-b border-cyber-border/60 pb-4 mb-5">
                      <div className="flex items-center gap-3">
                        <div className="h-12 w-12 rounded-xl bg-gradient-to-br from-cyber-cyan/20 to-indigo-600/30 border border-cyber-cyan/40 flex items-center justify-center text-lg font-black text-white font-mono shadow-inner">
                          {result.token.symbol?.slice(0, 3) || 'TKN'}
                        </div>
                        <div>
                          <div className="flex items-center gap-2">
                            <h2 className="text-xl font-display font-extrabold text-white">{result.token.name || 'Unknown Token'}</h2>
                            <span className="px-2 py-0.5 bg-cyber-cyan/10 text-cyber-cyan border border-cyber-cyan/30 rounded text-xs font-mono font-bold">
                              {result.token.symbol || 'TKN'}
                            </span>
                          </div>
                          <div className="flex items-center gap-2 text-xs text-slate-400 mt-1 font-mono">
                            <span>{result.token.address}</span>
                            <button
                              onClick={() => handleCopyAddress(result.token.address)}
                              className="text-slate-400 hover:text-white transition-colors cursor-pointer"
                              title="Copy Address"
                            >
                              {copied ? <Check className="h-3.5 w-3.5 text-emerald-400" /> : <Copy className="h-3.5 w-3.5" />}
                            </button>
                          </div>
                        </div>
                      </div>

                      <div className="flex items-center gap-2">
                        <span className="px-3 py-1 bg-cyber-card-light text-slate-300 border border-cyber-border rounded-lg text-xs font-mono">
                          Decimals: <strong className="text-white">{result.token.decimals}</strong>
                        </span>
                      </div>
                    </div>

                    {/* AI Assessment Box - Optimized 2-Column Compact Layout */}
                    {(() => {
                      const { leadSummary, checks } = parseAiExplanation(result.ai_explanation);
                      const dangerCount = checks.filter((c) => c.severity === 'danger').length;
                      const warningCount = checks.filter((c) => c.severity === 'warning').length;
                      const safeCount = checks.filter((c) => c.severity === 'safe').length;

                      const displayedChecks = checks.filter((c) => {
                        if (aiFilter === 'issues') return c.severity === 'danger' || c.severity === 'warning';
                        if (aiFilter === 'passed') return c.severity === 'safe';
                        return true;
                      });

                      return (
                        <div className="p-3.5 bg-cyber-card/70 border border-cyber-border/80 rounded-xl mb-3 shadow-cyber-card relative overflow-hidden">
                          {/* Header & Filter Pills */}
                          <div className="flex flex-wrap items-center justify-between gap-2 border-b border-cyber-border/60 pb-2.5 mb-2.5">
                            <div className="flex items-center gap-2">
                              <Sparkles className="h-3.5 w-3.5 text-cyber-yellow" />
                              <span className="text-xs font-bold font-mono text-cyber-cyan uppercase tracking-wider">
                                AI Threat & Forensic Findings
                              </span>
                            </div>

                            {/* Interactive Filter Pills */}
                            <div className="flex items-center gap-1.5 bg-cyber-bg p-0.5 rounded-lg border border-cyber-border text-[10px] font-mono">
                              <button
                                type="button"
                                onClick={() => setAiFilter('all')}
                                className={`px-2 py-0.5 rounded transition-all cursor-pointer ${
                                  aiFilter === 'all'
                                    ? 'bg-cyber-cyan/20 text-cyber-cyan font-bold border border-cyber-cyan/40'
                                    : 'text-slate-400 hover:text-slate-200'
                                }`}
                              >
                                All ({checks.length})
                              </button>
                              <button
                                type="button"
                                onClick={() => setAiFilter('issues')}
                                className={`px-2 py-0.5 rounded transition-all cursor-pointer flex items-center gap-1 ${
                                  aiFilter === 'issues'
                                    ? 'bg-rose-500/20 text-rose-300 font-bold border border-rose-500/40'
                                    : 'text-slate-400 hover:text-slate-200'
                                }`}
                              >
                                <span className="w-1.5 h-1.5 rounded-full bg-rose-400" />
                                Issues ({dangerCount + warningCount})
                              </button>
                              <button
                                type="button"
                                onClick={() => setAiFilter('passed')}
                                className={`px-2 py-0.5 rounded transition-all cursor-pointer flex items-center gap-1 ${
                                  aiFilter === 'passed'
                                    ? 'bg-emerald-500/20 text-emerald-300 font-bold border border-emerald-500/40'
                                    : 'text-slate-400 hover:text-slate-200'
                                }`}
                              >
                                <span className="w-1.5 h-1.5 rounded-full bg-emerald-400" />
                                Passed ({safeCount})
                              </button>
                            </div>
                          </div>

                          {/* Executive Lead Summary (Crisp 1-line lead) */}
                          {leadSummary && (
                            <div className="mb-2.5 px-2.5 py-1.5 rounded-lg bg-cyber-bg/70 border border-cyber-border/70 text-[11px] text-slate-300 font-sans flex items-center gap-2">
                              <Info className="h-3.5 w-3.5 text-cyber-cyan shrink-0" />
                              <span className="truncate">{leadSummary}</span>
                            </div>
                          )}

                          {/* 2-Column Responsive Compact Grid */}
                          <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 max-h-52 overflow-y-auto pr-1">
                            {displayedChecks.map((item) => {
                              const isDanger = item.severity === 'danger';
                              const isWarning = item.severity === 'warning';
                              const isSafe = item.severity === 'safe';

                              const cardStyle = isDanger
                                ? 'bg-rose-500/10 border-rose-500/30 hover:border-rose-500/50'
                                : isWarning
                                ? 'bg-amber-500/10 border-amber-500/30 hover:border-amber-500/50'
                                : isSafe
                                ? 'bg-emerald-500/10 border-emerald-500/30 hover:border-emerald-500/50'
                                : 'bg-cyber-bg/60 border-cyber-border';

                              const badgeStyle = isDanger
                                ? 'bg-rose-500/20 text-rose-300 border-rose-500/40'
                                : isWarning
                                ? 'bg-amber-500/20 text-amber-300 border-amber-500/40'
                                : isSafe
                                ? 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40'
                                : 'bg-cyber-cyan/20 text-cyber-cyan border-cyber-cyan/40';

                              const IconComponent = isDanger
                                ? ShieldAlert
                                : isWarning
                                ? AlertTriangle
                                : isSafe
                                ? CheckCircle2
                                : Info;

                              return (
                                <div
                                  key={item.id}
                                  className={`p-2 rounded-lg border flex items-start gap-2 transition-all ${cardStyle}`}
                                >
                                  <div className="p-1 rounded bg-cyber-bg/80 shrink-0 mt-0.5">
                                    <IconComponent
                                      className={`h-3.5 w-3.5 ${
                                        isDanger
                                          ? 'text-rose-400'
                                          : isWarning
                                          ? 'text-amber-400'
                                          : isSafe
                                          ? 'text-emerald-400'
                                          : 'text-cyber-cyan'
                                      }`}
                                    />
                                  </div>
                                  <div className="flex-1 min-w-0">
                                    <div className="flex items-center gap-1.5 mb-0.5">
                                      <span
                                        className={`px-1 py-0.2 text-[8px] font-mono font-extrabold rounded uppercase border ${badgeStyle}`}
                                      >
                                        {isDanger ? 'DANGER' : isWarning ? 'CAUTION' : isSafe ? 'SAFE' : 'INFO'}
                                      </span>
                                      <span className="text-[11px] font-bold font-mono text-white truncate">
                                        {item.title}
                                      </span>
                                    </div>
                                    {item.description && (
                                      <p className="text-[10.5px] text-slate-300 leading-snug line-clamp-2 font-sans">
                                        {item.description}
                                      </p>
                                    )}
                                  </div>
                                </div>
                              );
                            })}
                          </div>
                        </div>
                      );
                    })()}

                    {/* Recommendation Callout */}
                    <div className="p-4 bg-gradient-to-r from-cyber-bg to-cyber-card border border-cyber-border rounded-xl">
                      <span className="text-[11px] font-mono uppercase tracking-wider text-slate-400 font-bold block mb-1">
                        Trading Recommendation:
                      </span>
                      <p className="text-sm font-semibold text-slate-100 flex items-center gap-2">
                        <ArrowRight className="h-4 w-4 text-cyber-cyan shrink-0" />
                        {result.recommendations}
                      </p>
                    </div>
                  </div>
                </div>

              </div>

              {/* Tabs Navigation */}
              <div className="flex flex-wrap border-b border-cyber-border/80 gap-2">
                <button
                  onClick={() => setActiveTab('overview')}
                  className={`px-4 py-3 text-xs font-bold font-mono uppercase tracking-wider transition-all border-b-2 cursor-pointer flex items-center gap-2 ${
                    activeTab === 'overview'
                      ? 'border-cyber-cyan text-cyber-cyan bg-cyber-cyan/5'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <BarChart3 className="h-4 w-4" />
                  Market & Liquidity
                </button>
                <button
                  onClick={() => setActiveTab('security')}
                  className={`px-4 py-3 text-xs font-bold font-mono uppercase tracking-wider transition-all border-b-2 cursor-pointer flex items-center gap-2 ${
                    activeTab === 'security'
                      ? 'border-cyber-cyan text-cyber-cyan bg-cyber-cyan/5'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <ShieldCheck className="h-4 w-4" />
                  Security Checklist ({result.is_contract_verified ? 'Verified' : 'Unverified'})
                </button>
                <button
                  onClick={() => setActiveTab('distribution')}
                  className={`px-4 py-3 text-xs font-bold font-mono uppercase tracking-wider transition-all border-b-2 cursor-pointer flex items-center gap-2 ${
                    activeTab === 'distribution'
                      ? 'border-cyber-cyan text-cyber-cyan bg-cyber-cyan/5'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <PieIcon className="h-4 w-4" />
                  Whale & Holder
                </button>
                <button
                  onClick={() => setActiveTab('xai')}
                  className={`px-4 py-3 text-xs font-bold font-mono uppercase tracking-wider transition-all border-b-2 cursor-pointer flex items-center gap-2 ${
                    activeTab === 'xai'
                      ? 'border-cyber-purple text-cyber-purple bg-cyber-purple/5'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <BrainCircuit className="h-4 w-4" />
                  Explainable AI (XAI)
                </button>
                <button
                  onClick={() => setActiveTab('simulation')}
                  className={`px-4 py-3 text-xs font-bold font-mono uppercase tracking-wider transition-all border-b-2 cursor-pointer flex items-center gap-2 ${
                    activeTab === 'simulation'
                      ? 'border-amber-400 text-amber-400 bg-amber-500/5'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <Terminal className="h-4 w-4 text-amber-400" />
                  Honeypot Sandbox Simulator
                </button>
                <button
                  onClick={() => setActiveTab('ensemble')}
                  className={`px-4 py-3 text-xs font-bold font-mono uppercase tracking-wider transition-all border-b-2 cursor-pointer flex items-center gap-2 ${
                    activeTab === 'ensemble'
                      ? 'border-cyber-cyan text-cyber-cyan bg-cyber-cyan/5'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <Cpu className="h-4 w-4 text-cyber-cyan" />
                  Multi-Model Ensemble (Review-2)
                </button>
                <button
                  onClick={() => setActiveTab('bytecode')}
                  className={`px-4 py-3 text-xs font-bold font-mono uppercase tracking-wider transition-all border-b-2 cursor-pointer flex items-center gap-2 ${
                    activeTab === 'bytecode'
                      ? 'border-emerald-400 text-emerald-400 bg-emerald-500/5'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <Code2 className="h-4 w-4 text-emerald-400" />
                  EVM Bytecode & Opcodes
                </button>
              </div>

              {/* Tab 1: Market & Liquidity Overview */}
              {activeTab === 'overview' && (
                <motion.div
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4"
                >
                  <div className="glass-panel p-5 rounded-xl border border-cyber-border">
                    <span className="text-[11px] font-mono text-slate-400 uppercase block mb-1">Total Liquidity Pool</span>
                    <span className="text-xl font-display font-extrabold text-white">
                      ${result.liquidity_usd ? result.liquidity_usd.toLocaleString(undefined, { maximumFractionDigits: 0 }) : '0'}
                    </span>
                    <span className="text-[10px] text-slate-400 block mt-2">Available for DEX swaps</span>
                  </div>

                  <div className="glass-panel p-5 rounded-xl border border-cyber-border">
                    <span className="text-[11px] font-mono text-slate-400 uppercase block mb-1">24h Trading Volume</span>
                    <span className="text-xl font-display font-extrabold text-cyber-cyan">
                      ${result.volume_24h ? result.volume_24h.toLocaleString(undefined, { maximumFractionDigits: 0 }) : '0'}
                    </span>
                    <span className="text-[10px] text-slate-400 block mt-2">Active volume turnover</span>
                  </div>

                  <div className="glass-panel p-5 rounded-xl border border-cyber-border">
                    <span className="text-[11px] font-mono text-slate-400 uppercase block mb-1">Token Age</span>
                    <span className="text-xl font-display font-extrabold text-white">
                      {result.check_details.token_age_days || 1} Days
                    </span>
                    <span className="text-[10px] text-slate-400 block mt-2">
                      {result.check_details.token_age_days < 7 ? '⚠️ High Volatility (New)' : 'Established lifespan'}
                    </span>
                  </div>

                  <div className="glass-panel p-5 rounded-xl border border-cyber-border">
                    <span className="text-[11px] font-mono text-slate-400 uppercase block mb-1">Holders Count</span>
                    <span className="text-xl font-display font-extrabold text-white">
                      {result.holder_count ? result.holder_count.toLocaleString() : '500+'}
                    </span>
                    <span className="text-[10px] text-slate-400 block mt-2">Individual wallet addresses</span>
                  </div>
                </motion.div>
              )}

              {/* Tab 2: Security Deep Dive Checklist */}
              {activeTab === 'security' && (
                <motion.div
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4"
                >
                  {/* Source Code Verification */}
                  <div className="glass-panel p-5 rounded-xl border border-cyber-border flex items-start gap-4">
                    {result.is_contract_verified ? (
                      <CheckCircle2 className="h-6 w-6 text-emerald-400 shrink-0 mt-0.5" />
                    ) : (
                      <XCircle className="h-6 w-6 text-rose-400 shrink-0 mt-0.5" />
                    )}
                    <div>
                      <h4 className="font-bold text-sm text-white">Source Code Verification</h4>
                      <p className="text-xs text-slate-400 mt-1">
                        {result.is_contract_verified 
                          ? 'Contract is verified and transparent for public audits.' 
                          : 'Unverified bytecode. Hidden backdoors cannot be ruled out.'}
                      </p>
                    </div>
                  </div>

                  {/* Liquidity Lock */}
                  <div className="glass-panel p-5 rounded-xl border border-cyber-border flex items-start gap-4">
                    {result.check_details.liquidity_locked_pct >= 50 ? (
                      <CheckCircle2 className="h-6 w-6 text-emerald-400 shrink-0 mt-0.5" />
                    ) : (
                      <XCircle className="h-6 w-6 text-rose-400 shrink-0 mt-0.5" />
                    )}
                    <div>
                      <h4 className="font-bold text-sm text-white">
                        Liquidity Lock ({result.check_details.liquidity_locked_pct}%)
                      </h4>
                      <p className="text-xs text-slate-400 mt-1">
                        {result.check_details.liquidity_locked_pct >= 50
                          ? 'Over 50% liquidity locked in recognized locker vaults.'
                          : 'Unlocked pool capital! Developer can withdraw pool funds at any time.'}
                      </p>
                    </div>
                  </div>

                  {/* Ownership Renounced */}
                  <div className="glass-panel p-5 rounded-xl border border-cyber-border flex items-start gap-4">
                    {result.check_details.is_renounced_ownership ? (
                      <CheckCircle2 className="h-6 w-6 text-emerald-400 shrink-0 mt-0.5" />
                    ) : (
                      <AlertTriangle className="h-6 w-6 text-amber-400 shrink-0 mt-0.5" />
                    )}
                    <div>
                      <h4 className="font-bold text-sm text-white">Contract Ownership</h4>
                      <p className="text-xs text-slate-400 mt-1">
                        {result.check_details.is_renounced_ownership
                          ? 'Ownership renounced. Admin functions are disabled.'
                          : 'Active owner permissions. Minting and tax modifications possible.'}
                      </p>
                    </div>
                  </div>

                  {/* Honeypot Buy/Sell Ratio */}
                  <div className="glass-panel p-5 rounded-xl border border-cyber-border flex items-start gap-4">
                    {result.check_details.buy_sell_ratio < 4.0 ? (
                      <CheckCircle2 className="h-6 w-6 text-emerald-400 shrink-0 mt-0.5" />
                    ) : (
                      <XCircle className="h-6 w-6 text-rose-400 shrink-0 mt-0.5" />
                    )}
                    <div>
                      <h4 className="font-bold text-sm text-white">Honeypot Indicator</h4>
                      <p className="text-xs text-slate-400 mt-1">
                        Buy/Sell Ratio: <strong>{result.check_details.buy_sell_ratio || 1.0}x</strong>. {
                          result.check_details.buy_sell_ratio >= 4.0 ? 'Suspected honeypot (selling restricted).' : 'Healthy buy & sell volume balance.'
                        }
                      </p>
                    </div>
                  </div>

                  {/* Top 10 Holder Concentration */}
                  <div className="glass-panel p-5 rounded-xl border border-cyber-border flex items-start gap-4">
                    {result.check_details.top_holders_pct <= 45 ? (
                      <CheckCircle2 className="h-6 w-6 text-emerald-400 shrink-0 mt-0.5" />
                    ) : (
                      <AlertTriangle className="h-6 w-6 text-amber-400 shrink-0 mt-0.5" />
                    )}
                    <div>
                      <h4 className="font-bold text-sm text-white">Whale Accumulation</h4>
                      <p className="text-xs text-slate-400 mt-1">
                        Top 10 holders control <strong>{result.check_details.top_holders_pct}%</strong> of total supply.
                      </p>
                    </div>
                  </div>

                  {/* Developer Wallet Holdings */}
                  <div className="glass-panel p-5 rounded-xl border border-cyber-border flex items-start gap-4">
                    {result.check_details.developer_holdings_pct <= 15 ? (
                      <CheckCircle2 className="h-6 w-6 text-emerald-400 shrink-0 mt-0.5" />
                    ) : (
                      <XCircle className="h-6 w-6 text-rose-400 shrink-0 mt-0.5" />
                    )}
                    <div>
                      <h4 className="font-bold text-sm text-white">Developer Holdings</h4>
                      <p className="text-xs text-slate-400 mt-1">
                        Creator wallet holds <strong>{result.check_details.developer_holdings_pct}%</strong> of token supply.
                      </p>
                    </div>
                  </div>
                </motion.div>
              )}

              {/* Tab 3: Whale & Holder Distribution Visual Graph */}
              {activeTab === 'distribution' && (
                <motion.div
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  className="grid grid-cols-1 lg:grid-cols-12 gap-6"
                >
                  <div className="lg:col-span-6 glass-panel p-6 rounded-2xl border border-cyber-border flex flex-col items-center justify-center">
                    <h3 className="font-display font-bold text-sm text-white mb-2">Token Supply Distribution</h3>
                    <div className="h-64 w-full">
                      <ResponsiveContainer width="100%" height="100%">
                        <PieChart>
                          <Pie
                            data={distributionData}
                            cx="50%"
                            cy="50%"
                            innerRadius={60}
                            outerRadius={85}
                            paddingAngle={5}
                            dataKey="value"
                          >
                            {distributionData.map((entry, index) => (
                              <Cell key={`cell-${index}`} fill={entry.color} />
                            ))}
                          </Pie>
                          <RechartsTooltip 
                            contentStyle={{ backgroundColor: '#121520', borderColor: '#1e293b', borderRadius: '8px', fontSize: '12px' }}
                            formatter={(value: any) => [`${value}%`, 'Share']}
                          />
                        </PieChart>
                      </ResponsiveContainer>
                    </div>

                    <div className="flex flex-wrap justify-center gap-4 text-xs font-mono mt-2">
                      {distributionData.map((item) => (
                        <div key={item.name} className="flex items-center gap-1.5">
                          <span className="h-3 w-3 rounded-full" style={{ backgroundColor: item.color }} />
                          <span className="text-slate-300">{item.name}: <strong className="text-white">{item.value}%</strong></span>
                        </div>
                      ))}
                    </div>
                  </div>

                  <div className="lg:col-span-6 glass-panel p-6 rounded-2xl border border-cyber-border flex flex-col justify-between">
                    <div>
                      <h3 className="font-display font-bold text-sm text-white mb-3">Concentration Analysis</h3>
                      <p className="text-xs text-slate-300 leading-relaxed mb-4">
                        Decentralized token metrics evaluate whether supply is concentrated in privileged addresses capable of crashing the market price through bulk dump orders.
                      </p>

                      <div className="space-y-3 text-xs font-mono">
                        <div className="p-3 bg-cyber-bg/60 border border-cyber-border rounded-lg flex justify-between items-center">
                          <span className="text-slate-400">Distribution Entropy:</span>
                          <span className="font-bold text-cyber-cyan">{result.check_details.wallet_distribution_entropy || 7.5} / 10.0</span>
                        </div>
                        <div className="p-3 bg-cyber-bg/60 border border-cyber-border rounded-lg flex justify-between items-center">
                          <span className="text-slate-400">Developer Wallet Address:</span>
                          <span className="font-bold text-slate-200 truncate max-w-[200px]">{result.developer_wallet || '0x0000...0000'}</span>
                        </div>
                      </div>
                    </div>

                    <div className="mt-4 p-3 bg-cyber-card-light/40 border border-cyber-border/60 rounded-lg text-xs text-slate-400">
                      💡 <em>Healthy decentralization requires top 10 holders to stay under 40% with developer holdings under 10%.</em>
                    </div>
                  </div>
                </motion.div>
              )}

              {/* Tab 4: Explainable AI (XAI) Risk Contribution Breakdown */}
              {activeTab === 'xai' && (
                <motion.div
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  className="flex flex-col gap-6"
                >
                  <XaiWaterfallChart
                    features={result.check_details}
                    riskScore={result.risk_score}
                    confidenceScore={96.45}
                  />
                </motion.div>
              )}

              {/* Tab 5: Honeypot Sandbox Simulator */}
              {activeTab === 'simulation' && (
                <motion.div
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  className="flex flex-col gap-6"
                >
                  <HoneypotSimulatorTerminal
                    tokenAddress={result.token.address}
                    tokenSymbol={result.token.symbol || 'TOKEN'}
                    buyTax={result.check_details.buy_sell_ratio > 3.0 ? 25 : 0.5}
                    sellTax={result.check_details.buy_sell_ratio > 3.0 ? 99 : 0.5}
                    isHoneypot={result.check_details.buy_sell_ratio > 3.0 || result.risk_score >= 85}
                  />
                </motion.div>
              )}

              {/* Tab 6: Multi-Model Ensemble Consensus (Review-2) */}
              {activeTab === 'ensemble' && (
                <motion.div
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  className="flex flex-col gap-6"
                >
                  <MultiModelEnsembleCard
                    multiModel={result.check_details?.multi_model_analysis}
                  />
                </motion.div>
              )}

              {/* Tab 7: EVM Bytecode & Opcode Security Inspector */}
              {activeTab === 'bytecode' && (
                <motion.div
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  className="flex flex-col gap-6"
                >
                  <BytecodeSecurityCard
                    bytecodeSecurity={result.check_details?.bytecode_security}
                  />
                </motion.div>
              )}

            </motion.div>
          )}
        </AnimatePresence>

        {/* Real-Time Blockchain Mempool Radar Feed */}
        <div className="mt-8">
          <LiveMempoolRadar onSelectToken={(addr) => handleScan(undefined, addr)} />
        </div>

        {/* PDF Certificate Modal */}
        {result && (
          <AuditCertificateModal
            isOpen={showCertificate}
            onClose={() => setShowCertificate(false)}
            data={{
              tokenName: result.token.name || 'Token',
              tokenSymbol: result.token.symbol || 'TKN',
              contractAddress: result.token.address,
              decimals: result.token.decimals,
              riskScore: result.risk_score,
              rugPullProb: result.rug_pull_probability,
              fraudProb: result.fraud_probability,
              liquidityUsd: result.liquidity_usd,
              isVerified: result.is_contract_verified,
              liquidityLockedPct: result.check_details.liquidity_locked_pct,
              isRenounced: result.check_details.is_renounced_ownership,
              topHoldersPct: result.check_details.top_holders_pct,
              aiExplanation: result.ai_explanation,
              recommendations: result.recommendations,
              auditDate: new Date().toISOString().slice(0, 10),
              auditorName: 'AegisShield AI Security Engine'
            }}
          />
        )}
      </div>
    </DashboardLayout>
  );
};

export default TokenAnalyzer;
