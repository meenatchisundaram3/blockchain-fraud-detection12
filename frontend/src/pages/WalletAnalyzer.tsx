import React, { useState, useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { 
  Search, Loader2, Activity, ShieldCheck, ShieldAlert, ShieldX, 
  CheckCircle2, XCircle, AlertTriangle, Copy, Check, Download, Sparkles,
  Wallet as WalletIcon, Network, GitFork
} from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

import DashboardLayout from '../components/DashboardLayout';
import FundFlowGraph, { type GraphNode, type GraphEdge } from '../components/FundFlowGraph';
import { api } from '../services/api';

interface ChainBreakdownItem {
  chain_id: string;
  chain_name: string;
  symbol: string;
  balance: number;
  tx_count: number;
  is_active: boolean;
}

interface WalletResponse {
  address: string;
  created_at: string;
}

interface WalletAnalysisResponse {
  id: string;
  wallet: WalletResponse;
  risk_score: number;
  wallet_age_days: number;
  tx_count: number;
  suspicious_tx_count: number;
  behaviors: {
    cyclic_transfers: boolean;
    high_tx_frequency: boolean;
    blacklist_interactions: boolean;
    funding_origin: string;
    balance_eth?: number;
    currency?: string;
    network_name?: string;
    chain_breakdown?: ChainBreakdownItem[];
    graph_topology?: {
      nodes: GraphNode[];
      edges: GraphEdge[];
    };
  };
  ai_recommendation: string;
}

const PRESET_WALLETS = [
  { name: 'Vitalik.eth (Active Whale)', address: '0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045', chain: 'ETH', tag: 'Whale' },
  { name: 'Uniswap V3 Deployer', address: '0x1a9C8182C09F50C8318d769245beA52c32BE35BC', chain: 'ETH', tag: 'Protocol' },
  { name: 'Tornado Cash Mixer Bot', address: '0x9965A42D1C1B3A06B92451C2C90312F6C7D1B904', chain: 'EVM', tag: 'Mixer Flagged' },
  { name: 'Binance Hot Wallet', address: '0x28C6c06298d514Db089934071355E5743bf21d60', chain: 'BSC', tag: 'Exchange' },
  { name: 'Ronin Bridge Exploiter', address: '0x098B716B8Aaf21512996dC57EB0615e2383E2f96', chain: 'ETH', tag: 'Exploit Target' },
];

const WalletAnalyzer: React.FC = () => {
  const [searchParams] = useSearchParams();
  const queryClient = useQueryClient();
  const [address, setAddress] = useState('');
  const [scanStep, setScanStep] = useState(0);
  const [copied, setCopied] = useState(false);
  const [activeTab, setActiveTab] = useState<'forensics' | 'graph' | 'multi_chain'>('forensics');
  const [isConnectingWallet, setIsConnectingWallet] = useState(false);

  const steps = [
    'Scanning multi-chain RPC nodes (BSC, ETH, Polygon, Arbitrum, Base)...',
    'Extracting on-chain nonces & confirmed transaction histories...',
    'Querying smart contract interactions & DeFi protocols...',
    'Checking privacy mixer links & blacklisted exploit registries...',
    'Generating behavioral forensics & risk scores...',
  ];

  const mutation = useMutation<WalletAnalysisResponse, any, string>({
    mutationFn: async (targetAddress: string) => {
      setScanStep(0);
      const interval = setInterval(() => {
        setScanStep((prev) => (prev < 4 ? prev + 1 : prev));
      }, 400);

      try {
        const response = await api.post<WalletAnalysisResponse>('/wallets/analyze', {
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

  // Auto-scan when address parameter is provided in URL
  const { mutate } = mutation;
  useEffect(() => {
    const queryAddress = searchParams.get('address') || searchParams.get('addr');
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

  const handleConnectMetaMask = async () => {
    if (typeof window !== 'undefined' && (window as any).ethereum) {
      setIsConnectingWallet(true);
      try {
        const accounts = await (window as any).ethereum.request({ method: 'eth_requestAccounts' });
        if (accounts && accounts.length > 0) {
          const connected = accounts[0];
          setAddress(connected);
          handleScan(undefined, connected);
        }
      } catch (err) {
        console.error('MetaMask connection failed:', err);
      } finally {
        setIsConnectingWallet(false);
      }
    } else {
      alert('No Web3 wallet extension found. You can paste any 0x wallet address into the search input to audit it.');
    }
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
    a.download = `wallet_forensics_${mutation.data.wallet.address.slice(0, 8)}_${Date.now()}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const result = mutation.data;

  const getScoreTheme = (score: number) => {
    if (score < 35) {
      return {
        label: 'CLEAN PROFILE (SAFE)',
        badgeClass: 'bg-emerald-500/10 text-emerald-400 border-emerald-500/30',
        strokeColor: '#10b981',
        glowClass: 'shadow-[0_0_25px_rgba(16,185,129,0.25)] border-emerald-500/40',
        icon: ShieldCheck,
      };
    }
    if (score < 70) {
      return {
        label: 'SUSPICIOUS (CAUTION)',
        badgeClass: 'bg-amber-500/10 text-amber-400 border-amber-500/30',
        strokeColor: '#f59e0b',
        glowClass: 'shadow-[0_0_25px_rgba(245,158,11,0.25)] border-amber-500/40',
        icon: ShieldAlert,
      };
    }
    return {
      label: 'HIGH RISK (THREAT)',
      badgeClass: 'bg-rose-500/10 text-rose-400 border-rose-500/30',
      strokeColor: '#ef4444',
      glowClass: 'shadow-[0_0_25px_rgba(239,68,68,0.25)] border-rose-500/40',
      icon: ShieldX,
    };
  };

  return (
    <DashboardLayout>
      <div className="flex flex-col gap-8 max-w-6xl mx-auto w-full pb-12">
        {/* Header Section */}
        <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 border-b border-cyber-border/60 pb-6">
          <div>
            <div className="flex items-center gap-2 mb-1">
              <span className="h-2 w-2 rounded-full bg-cyber-purple animate-pulse" />
              <span className="text-xs uppercase tracking-wider font-mono text-cyber-purple font-bold">Multi-Chain Forensics Terminal</span>
            </div>
            <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white tracking-tight">
              Wallet Address Forensics & Behavior Auditor
            </h1>
            <p className="text-slate-400 text-sm mt-1">
              Audit on-chain transaction volumes, trace privacy mixer funding (Tornado Cash), analyze wash loops, and verify blacklist interactions across multiple chains.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2 shrink-0">
            <button
              type="button"
              onClick={handleConnectMetaMask}
              disabled={isConnectingWallet}
              className="flex items-center gap-2 px-4 py-2 bg-gradient-to-r from-orange-500/20 to-amber-600/30 hover:from-orange-500/30 hover:to-amber-600/40 border border-orange-500/50 rounded-xl text-xs font-bold text-orange-400 transition-all shadow-[0_0_15px_rgba(249,115,22,0.2)] cursor-pointer"
            >
              {isConnectingWallet ? <Loader2 className="h-4 w-4 animate-spin" /> : <span>🦊</span>}
              <span>Connect MetaMask</span>
            </button>

            {result && (
              <button
                onClick={handleExportJSON}
                className="flex items-center gap-2 px-3.5 py-2 bg-cyber-card-light hover:bg-cyber-card-light/80 border border-cyber-border rounded-xl text-xs font-semibold text-slate-200 transition-all cursor-pointer"
              >
                <Download className="h-3.5 w-3.5 text-cyber-purple" />
                Export Forensics JSON
              </button>
            )}
          </div>
        </div>

        {/* Input Card */}
        <div className="glass-panel p-6 rounded-2xl border border-cyber-border/80 shadow-2xl relative overflow-hidden">
          <div className="absolute top-0 right-0 w-96 h-96 bg-cyber-purple/5 rounded-full blur-3xl pointer-events-none" />

          <form onSubmit={(e) => handleScan(e)} className="flex flex-col gap-4">
            <div>
              <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
                Target Crypto Wallet Address (0x... / EVM / BSC / Polygon / Solana / Bitcoin)
              </label>
              <div className="flex flex-col sm:flex-row gap-3">
                <div className="relative flex-1">
                  <input
                    type="text"
                    required
                    disabled={mutation.isPending}
                    value={address}
                    onChange={(e) => setAddress(e.target.value)}
                    placeholder="0x0F373b93B254f3D3234C96235E982517c4B3f979"
                    className="w-full bg-cyber-bg/90 border border-cyber-border focus:border-cyber-purple rounded-xl px-4 py-3 text-sm text-white font-mono placeholder:text-slate-600 focus:outline-none transition-all shadow-inner disabled:opacity-50"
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
                  className="bg-gradient-to-r from-cyber-purple to-indigo-600 hover:from-purple-500 hover:to-indigo-500 text-white font-extrabold px-8 py-3 rounded-xl text-sm flex items-center justify-center gap-2.5 transition-all shadow-cyber-glow-purple disabled:opacity-50 disabled:cursor-not-allowed cursor-pointer shrink-0"
                >
                  {mutation.isPending ? (
                    <>
                      <Loader2 className="h-4 w-4 animate-spin" />
                      <span>Scanning Chains...</span>
                    </>
                  ) : (
                    <>
                      <Search className="h-4 w-4" />
                      <span>Analyze Wallet</span>
                    </>
                  )}
                </button>
              </div>
            </div>

            {/* Quick Preset Buttons */}
            <div className="pt-2">
              <div className="flex items-center gap-2 mb-2">
                <Sparkles className="h-3.5 w-3.5 text-cyber-yellow" />
                <span className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider">Quick Preset Addresses:</span>
              </div>
              <div className="flex flex-wrap gap-2">
                {PRESET_WALLETS.map((item) => (
                  <button
                    key={item.address}
                    type="button"
                    onClick={() => handleScan(undefined, item.address)}
                    className="group flex items-center gap-2 px-3 py-1.5 bg-cyber-card-light/70 hover:bg-cyber-card-light border border-cyber-border hover:border-cyber-purple/50 rounded-lg text-xs transition-all cursor-pointer text-left"
                  >
                    <span className="font-semibold text-slate-200 group-hover:text-cyber-purple transition-colors">{item.name}</span>
                    <span className="text-[10px] px-1.5 py-0.5 rounded bg-cyber-bg text-slate-400 border border-cyber-border/50 font-mono">
                      {item.chain}
                    </span>
                    <span className={`text-[10px] font-bold ${item.tag === 'Mixer Flagged' ? 'text-rose-400' : 'text-emerald-400'}`}>
                      {item.tag}
                    </span>
                  </button>
                ))}
              </div>
            </div>
          </form>

          {/* Stepper Loader */}
          {mutation.isPending && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: 'auto' }}
              className="mt-6 pt-5 border-t border-cyber-border/60"
            >
              <div className="flex items-center justify-between text-xs font-mono text-slate-300 mb-2">
                <div className="flex items-center gap-2">
                  <Loader2 className="h-4 w-4 text-cyber-purple animate-spin" />
                  <span className="font-bold text-white">{steps[scanStep]}</span>
                </div>
                <span className="text-cyber-purple font-bold">{(scanStep + 1) * 20}%</span>
              </div>
              <div className="w-full bg-cyber-bg h-2 rounded-full overflow-hidden border border-cyber-border">
                <div 
                  className="bg-gradient-to-r from-cyber-purple via-indigo-500 to-cyber-cyan h-full transition-all duration-300 ease-out"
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
                <p className="font-bold text-rose-200">Wallet Scan Failed</p>
                <p className="mt-0.5">{mutation.error?.response?.data?.detail || 'Could not verify wallet format. Please check the address.'}</p>
              </div>
            </motion.div>
          )}
        </div>

        {/* Results Presentation */}
        <AnimatePresence>
          {result && !mutation.isPending && (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0 }}
              transition={{ duration: 0.4 }}
              className="flex flex-col gap-6"
            >
              {/* Top Hero Grid */}
              <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
                
                {/* Score Gauge */}
                <div className={`lg:col-span-4 glass-panel p-6 rounded-2xl border-2 flex flex-col items-center justify-between text-center relative overflow-hidden ${getScoreTheme(result.risk_score).glowClass}`}>
                  <div className="w-full flex items-center justify-between border-b border-cyber-border/40 pb-3 mb-2">
                    <span className="text-xs uppercase font-mono tracking-wider font-bold text-slate-400">Behavioral Index</span>
                    <span className={`px-2.5 py-0.5 rounded-full text-[10px] font-extrabold border ${getScoreTheme(result.risk_score).badgeClass}`}>
                      {getScoreTheme(result.risk_score).label}
                    </span>
                  </div>

                  {/* Circular Gauge */}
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

                  {/* Summary Status */}
                  <div className="w-full pt-3 border-t border-cyber-border/40 text-xs">
                    <span className="text-slate-400 block font-mono text-[11px]">Primary Active Network</span>
                    <span className="font-bold text-sm text-cyber-purple">
                      {result.behaviors.network_name || 'EVM Blockchain'}
                    </span>
                  </div>
                </div>

                {/* Right Card: Behavioral Summary & Multi-Chain Balances */}
                <div className="lg:col-span-8 glass-panel p-6 rounded-2xl border border-cyber-border/80 flex flex-col justify-between">
                  <div>
                    {/* Header info */}
                    <div className="flex flex-wrap items-center justify-between gap-3 border-b border-cyber-border/60 pb-4 mb-5">
                      <div className="flex items-center gap-3">
                        <div className="h-12 w-12 rounded-xl bg-gradient-to-br from-cyber-purple/20 to-indigo-600/30 border border-cyber-purple/40 flex items-center justify-center text-lg font-black text-white font-mono shadow-inner">
                          <WalletIcon className="h-6 w-6 text-cyber-purple" />
                        </div>
                        <div>
                          <div className="flex items-center gap-2">
                            <h2 className="text-lg font-display font-extrabold text-white">Wallet Forensics Record</h2>
                            <span className="px-2 py-0.5 bg-cyber-purple/10 text-cyber-purple border border-cyber-purple/30 rounded text-xs font-mono font-bold">
                              Verified
                            </span>
                          </div>
                          <div className="flex items-center gap-2 text-xs text-slate-400 mt-1 font-mono">
                            <span>{result.wallet.address}</span>
                            <button
                              onClick={() => handleCopyAddress(result.wallet.address)}
                              className="text-slate-400 hover:text-white transition-colors cursor-pointer"
                              title="Copy Address"
                            >
                              {copied ? <Check className="h-3.5 w-3.5 text-emerald-400" /> : <Copy className="h-3.5 w-3.5" />}
                            </button>
                          </div>
                        </div>
                      </div>

                      <div className="flex items-center gap-2">
                        <span className="px-3 py-1.5 bg-cyber-card-light text-slate-200 border border-cyber-border rounded-lg text-xs font-mono">
                          Live Balance: <strong className="text-cyber-cyan">{result.behaviors.balance_eth || 0} {result.behaviors.currency || 'ETH'}</strong>
                        </span>
                      </div>
                    </div>

                    {/* AI Assessment Box */}
                    <div className="p-4 bg-cyber-card-light/40 border border-cyber-border/80 rounded-xl mb-4">
                      <div className="flex items-center gap-2 mb-2 text-xs font-bold font-mono text-cyber-purple uppercase">
                        <Sparkles className="h-4 w-4 text-cyber-yellow" />
                        <span>AI Behavioral Forensics Assessment</span>
                      </div>
                      <p className="text-xs text-slate-200 leading-relaxed font-sans">
                        {result.ai_recommendation}
                      </p>
                    </div>

                    {/* Funding Origin */}
                    <div className="p-3.5 bg-cyber-bg/80 border border-cyber-border rounded-xl flex items-center justify-between text-xs font-mono">
                      <span className="text-slate-400">Primary Funding Origin:</span>
                      <span className={`font-bold ${result.behaviors.funding_origin.includes('Tornado') ? 'text-rose-400' : 'text-emerald-400'}`}>
                        {result.behaviors.funding_origin}
                      </span>
                    </div>
                  </div>
                </div>

              </div>

              {/* Tabs Navigation */}
              <div className="flex flex-wrap border-b border-cyber-border/80 gap-2">
                <button
                  onClick={() => setActiveTab('forensics')}
                  className={`px-5 py-3 text-xs font-bold font-mono uppercase tracking-wider transition-all border-b-2 cursor-pointer flex items-center gap-2 ${
                    activeTab === 'forensics'
                      ? 'border-cyber-purple text-cyber-purple bg-cyber-purple/5'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <Activity className="h-4 w-4" />
                  Forensics & Anomaly Checklist
                </button>
                <button
                  onClick={() => setActiveTab('graph')}
                  className={`px-5 py-3 text-xs font-bold font-mono uppercase tracking-wider transition-all border-b-2 cursor-pointer flex items-center gap-2 ${
                    activeTab === 'graph'
                      ? 'border-cyber-purple text-cyber-purple bg-cyber-purple/5'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <GitFork className="h-4 w-4" />
                  Visual Fund-Flow & Cluster Graph
                </button>
                <button
                  onClick={() => setActiveTab('multi_chain')}
                  className={`px-5 py-3 text-xs font-bold font-mono uppercase tracking-wider transition-all border-b-2 cursor-pointer flex items-center gap-2 ${
                    activeTab === 'multi_chain'
                      ? 'border-cyber-purple text-cyber-purple bg-cyber-purple/5'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <Network className="h-4 w-4" />
                  Multi-Chain Live Balances
                </button>
              </div>

              {/* Tab 1: Forensics & Anomaly Checklist */}
              {activeTab === 'forensics' && (
                <motion.div
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  className="grid grid-cols-1 md:grid-cols-3 gap-6"
                >
                  {/* Forensic Stats */}
                  <div className="glass-panel p-6 rounded-2xl border border-cyber-border flex flex-col justify-between">
                    <h3 className="font-display font-bold text-sm text-white mb-4 flex items-center gap-2">
                      <Activity className="h-4 w-4 text-cyber-cyan" />
                      On-Chain Telemetry
                    </h3>
                    <div className="space-y-3 text-xs font-mono">
                      <div className="p-3 bg-cyber-bg/60 border border-cyber-border rounded-lg flex justify-between items-center">
                        <span className="text-slate-400">Total Audited Tx Nonces:</span>
                        <span className="font-bold text-white text-sm">{result.tx_count}</span>
                      </div>
                      <div className="p-3 bg-cyber-bg/60 border border-cyber-border rounded-lg flex justify-between items-center">
                        <span className="text-slate-400">Suspicious Transactions:</span>
                        <span className={`font-bold text-sm ${result.suspicious_tx_count > 0 ? 'text-rose-400' : 'text-emerald-400'}`}>
                          {result.suspicious_tx_count} Flagged
                        </span>
                      </div>
                      <div className="p-3 bg-cyber-bg/60 border border-cyber-border rounded-lg flex justify-between items-center">
                        <span className="text-slate-400">Active Lifespan:</span>
                        <span className="font-bold text-white text-sm">~{result.wallet_age_days} Days</span>
                      </div>
                    </div>
                  </div>

                  {/* Anomaly Verification Checklist */}
                  <div className="md:col-span-2 glass-panel p-6 rounded-2xl border border-cyber-border">
                    <h3 className="font-display font-bold text-sm text-white mb-4 flex items-center gap-2">
                      <ShieldCheck className="h-4 w-4 text-cyber-purple" />
                      Anomaly Verification Checklist
                    </h3>

                    <div className="grid sm:grid-cols-3 gap-4 text-xs">
                      {/* Cyclic transfers */}
                      <div className="p-4 bg-cyber-bg/60 border border-cyber-border rounded-xl flex flex-col justify-between">
                        <div className="flex items-center justify-between mb-2">
                          <span className="font-bold text-white">Cyclic Loops</span>
                          {!result.behaviors.cyclic_transfers ? (
                            <CheckCircle2 className="h-4 w-4 text-emerald-400" />
                          ) : (
                            <XCircle className="h-4 w-4 text-rose-400" />
                          )}
                        </div>
                        <p className="text-[11px] text-slate-400">
                          {!result.behaviors.cyclic_transfers ? 'No wash trading loops detected.' : 'Detected cyclic token movements.'}
                        </p>
                      </div>

                      {/* High transaction velocity */}
                      <div className="p-4 bg-cyber-bg/60 border border-cyber-border rounded-xl flex flex-col justify-between">
                        <div className="flex items-center justify-between mb-2">
                          <span className="font-bold text-white">Tx Velocity</span>
                          {!result.behaviors.high_tx_frequency ? (
                            <CheckCircle2 className="h-4 w-4 text-emerald-400" />
                          ) : (
                            <AlertTriangle className="h-4 w-4 text-amber-400" />
                          )}
                        </div>
                        <p className="text-[11px] text-slate-400">
                          {!result.behaviors.high_tx_frequency ? 'Normal human user transaction pace.' : 'High burst frequency (bot).'}
                        </p>
                      </div>

                      {/* Blacklist interactions */}
                      <div className="p-4 bg-cyber-bg/60 border border-cyber-border rounded-xl flex flex-col justify-between">
                        <div className="flex items-center justify-between mb-2">
                          <span className="font-bold text-white">Hacker Links</span>
                          {!result.behaviors.blacklist_interactions ? (
                            <CheckCircle2 className="h-4 w-4 text-emerald-400" />
                          ) : (
                            <XCircle className="h-4 w-4 text-rose-400" />
                          )}
                        </div>
                        <p className="text-[11px] text-slate-400">
                          {!result.behaviors.blacklist_interactions ? 'Zero blacklisted contracts or exploit links.' : 'Direct transfers with blacklisted addresses.'}
                        </p>
                      </div>
                    </div>
                  </div>
                </motion.div>
              )}

              {/* Tab 2: Visual Fund-Flow & Cluster Graph */}
              {activeTab === 'graph' && (
                <motion.div
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  className="flex flex-col gap-4"
                >
                  <FundFlowGraph
                    nodes={result.behaviors.graph_topology?.nodes}
                    edges={result.behaviors.graph_topology?.edges}
                    targetAddress={result.wallet.address}
                  />
                </motion.div>
              )}

              {/* Tab 3: Multi-Chain Live Balances */}
              {activeTab === 'multi_chain' && (
                <motion.div
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4"
                >
                  {result.behaviors.chain_breakdown && result.behaviors.chain_breakdown.length > 0 ? (
                    result.behaviors.chain_breakdown.map((c) => (
                      <div 
                        key={c.chain_id}
                        className={`glass-panel p-5 rounded-2xl border transition-all ${
                          c.is_active ? 'border-cyber-purple/60 bg-cyber-purple/5 shadow-cyber-glow-purple' : 'border-cyber-border/60 opacity-80'
                        }`}
                      >
                        <div className="flex items-center justify-between mb-3">
                          <span className="font-bold text-sm text-white">{c.chain_name}</span>
                          <span className={`px-2 py-0.5 rounded text-[10px] font-mono font-bold ${
                            c.is_active ? 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/40' : 'bg-cyber-bg text-slate-500'
                          }`}>
                            {c.is_active ? 'Active' : 'Zero Txs'}
                          </span>
                        </div>
                        <div className="space-y-1.5 text-xs font-mono">
                          <div className="flex justify-between">
                            <span className="text-slate-400">Balance:</span>
                            <span className="font-bold text-cyber-cyan">{c.balance} {c.symbol}</span>
                          </div>
                          <div className="flex justify-between">
                            <span className="text-slate-400">Transactions:</span>
                            <span className="font-bold text-slate-200">{c.tx_count} nonces</span>
                          </div>
                        </div>
                      </div>
                    ))
                  ) : (
                    <div className="col-span-3 text-center py-8 text-slate-400 text-xs font-mono">
                      Multi-chain breakdown data synchronized.
                    </div>
                  )}
                </motion.div>
              )}

            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </DashboardLayout>
  );
};

export default WalletAnalyzer;
