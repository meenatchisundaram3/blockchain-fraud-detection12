import React, { useState } from 'react';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { Search, Loader2, Check, X, AlertTriangle } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

import DashboardLayout from '../components/DashboardLayout';
import { api } from '../services/api';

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
  };
  ai_explanation: string;
  recommendations: string;
}

const TokenAnalyzer: React.FC = () => {
  const queryClient = useQueryClient();
  const [address, setAddress] = useState('');
  const [scanStep, setScanStep] = useState(0);

  const steps = [
    'Connecting to blockchain nodes...',
    'Querying Etherscan contract verification...',
    'Auditing locked liquidity pool contracts...',
    'Calculating wallet distribution entropy...',
    'Running ML fraud classifiers & scoring...',
  ];

  const mutation = useMutation<TokenAnalysisResponse, any, string>({
    mutationFn: async (targetAddress: string) => {
      // Simulate stepping through loader stages for visual excellence
      setScanStep(0);
      const interval = setInterval(() => {
        setScanStep((prev) => (prev < 4 ? prev + 1 : prev));
      }, 500);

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
      // Invalidate dashboard queries to refresh stats cards
      queryClient.invalidateQueries({ queryKey: ['dashboard-stats'] });
      queryClient.invalidateQueries({ queryKey: ['dashboard-recent-activity'] });
      queryClient.invalidateQueries({ queryKey: ['dashboard-risk-distribution'] });
    },
  });

  const handleScan = (e: React.FormEvent) => {
    e.preventDefault();
    if (!address) return;
    mutation.mutate(address.trim());
  };

  const getScoreGlow = (score: number) => {
    if (score < 40) return 'shadow-cyber-glow-green border-cyber-green/50';
    if (score < 75) return 'shadow-cyber-glow-yellow border-cyber-yellow/50';
    return 'shadow-cyber-glow-red border-cyber-red/50';
  };

  const getRating = (score: number) => {
    if (score < 40) return { label: 'LOW RISK', text: 'Clean rating' };
    if (score < 75) return { label: 'SUSPICIOUS', text: 'Warning flags detected' };
    return { label: 'HIGH THREAT', text: 'Critical vulnerabilities' };
  };

  const result = mutation.data;

  return (
    <DashboardLayout>
      <div className="flex flex-col gap-8 max-w-5xl mx-auto w-full">
        <div>
          <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white">Smart Contract Auditor</h1>
          <p className="text-slate-400 text-xs mt-1">Audit token contracts for locked liquidity, developer concentration, ownership renouncements, and backdoor risks.</p>
        </div>

        {/* Input Card */}
        <div className="glass-panel p-6 rounded-xl border border-cyber-border">
          <form onSubmit={handleScan} className="flex flex-col md:flex-row gap-4 items-end">
            <div className="flex-1 w-full">
              <label className="block text-xs font-semibold uppercase tracking-wider text-slate-400 mb-2">
                Token Contract Address (Ethereum / BSC)
              </label>
              <input
                type="text"
                required
                disabled={mutation.isPending}
                value={address}
                onChange={(e) => setAddress(e.target.value)}
                placeholder="0x71C7656EC7ab88b098defB751B7401B5f6d8976F"
                className="w-full bg-cyber-bg border border-cyber-border rounded-lg px-4 py-2.5 text-xs text-white focus:outline-none focus:border-cyber-cyan font-mono transition-colors disabled:opacity-50"
              />
            </div>
            <button
              type="submit"
              disabled={mutation.isPending}
              className="w-full md:w-auto bg-cyber-cyan hover:bg-cyan-500 text-black font-bold px-6 py-2.5 rounded-lg text-xs flex items-center justify-center gap-2 transition-all shadow-cyber-glow-cyan disabled:opacity-50 disabled:cursor-not-allowed shrink-0"
            >
              {mutation.isPending ? (
                <>
                  <Loader2 className="h-4 w-4 animate-spin" />
                  Auditing Token...
                </>
              ) : (
                <>
                  <Search className="h-4 w-4" />
                  Analyze Code
                </>
              )}
            </button>
          </form>

          {/* Mutation Pending Steps Loader */}
          {mutation.isPending && (
            <div className="mt-6 border-t border-cyber-border pt-4 text-xs font-mono text-slate-400">
              <div className="flex items-center gap-3">
                <Loader2 className="h-4 w-4 text-cyber-cyan animate-spin" />
                <span>{steps[scanStep]}</span>
              </div>
              <div className="w-full bg-cyber-card h-1.5 rounded-full overflow-hidden mt-3">
                <div 
                  className="bg-cyber-cyan h-full transition-all duration-300"
                  style={{ width: `${(scanStep + 1) * 20}%` }}
                />
              </div>
            </div>
          )}

          {mutation.isError && (
            <div className="mt-6 bg-cyber-red/10 border border-cyber-red/40 rounded-lg p-3 text-xs text-cyber-red flex items-center gap-2">
              <AlertTriangle className="h-4 w-4 shrink-0" />
              {mutation.error?.response?.data?.detail || 'Audit request failed. Please check the contract address format.'}
            </div>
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
              className="grid md:grid-cols-3 gap-8"
            >
              
              {/* Left Score Card */}
              <div className="md:col-span-1 flex flex-col gap-6">
                <div className={`glass-panel p-6 rounded-xl border-2 flex flex-col items-center justify-center text-center ${getScoreGlow(result.risk_score)}`}>
                  <p className="text-xs text-slate-400 font-bold uppercase tracking-wider mb-4">Aegis Safety Index</p>
                  
                  {/* Gauge indicator */}
                  <div className="relative h-36 w-36 flex items-center justify-center mb-4">
                    <svg className="w-full h-full transform -rotate-90" viewBox="0 0 100 100">
                      <circle cx="50" cy="50" r="40" stroke="rgba(255,255,255,0.05)" strokeWidth="6" fill="transparent" />
                      <circle 
                        cx="50" 
                        cy="50" 
                        r="40" 
                        stroke={result.risk_score > 70 ? '#ef4444' : result.risk_score > 40 ? '#f59e0b' : '#10b981'} 
                        strokeWidth="6" 
                        fill="transparent" 
                        strokeDasharray="251.2"
                        strokeDashoffset={251.2 - (251.2 * result.risk_score) / 100}
                        strokeLinecap="round"
                        className="transition-all duration-1000"
                      />
                    </svg>
                    <div className="absolute flex flex-col items-center">
                      <span className="text-3xl font-display font-extrabold text-white">{result.risk_score}</span>
                      <span className="text-[10px] text-slate-400 font-semibold font-mono">/ 100</span>
                    </div>
                  </div>

                  <span className={`px-3 py-1 rounded text-xs font-bold ${
                    result.risk_score < 40 ? 'bg-cyber-green/10 text-cyber-green' :
                    result.risk_score < 75 ? 'bg-cyber-yellow/10 text-cyber-yellow' :
                    'bg-cyber-red/10 text-cyber-red'
                  }`}>
                    {getRating(result.risk_score).label}
                  </span>
                  <p className="text-[10px] text-slate-400 mt-2">{getRating(result.risk_score).text}</p>
                </div>

                {/* Token Details Metadata */}
                <div className="glass-panel p-6 rounded-xl border border-cyber-border">
                  <h3 className="font-display font-bold text-sm text-white mb-4">Token Parameters</h3>
                  <div className="space-y-3 text-xs">
                    <div className="flex justify-between py-1.5 border-b border-cyber-border/40">
                      <span className="text-slate-400">Token Name</span>
                      <span className="font-bold text-white">{result.token.name}</span>
                    </div>
                    <div className="flex justify-between py-1.5 border-b border-cyber-border/40">
                      <span className="text-slate-400">Symbol</span>
                      <span className="font-bold text-cyber-cyan">{result.token.symbol}</span>
                    </div>
                    <div className="flex justify-between py-1.5 border-b border-cyber-border/40">
                      <span className="text-slate-400">Decimals</span>
                      <span className="font-bold text-white">{result.token.decimals}</span>
                    </div>
                    <div className="flex justify-between py-1.5">
                      <span className="text-slate-400">Liquidity pool</span>
                      <span className="font-bold text-slate-200">
                        ${result.liquidity_usd ? result.liquidity_usd.toLocaleString(undefined, { maximumFractionDigits: 0 }) : '0'}
                      </span>
                    </div>
                  </div>
                </div>
              </div>

              {/* Right Content Panels */}
              <div className="md:col-span-2 flex flex-col gap-6">
                
                {/* AI Explanation & Recommendations */}
                <div className="glass-panel p-6 rounded-xl border border-cyber-border">
                  <h3 className="font-display font-bold text-md text-white mb-3">AI Safety Breakdown</h3>
                  <p className="text-xs text-slate-300 leading-relaxed mb-6 font-sans">
                    {result.ai_explanation}
                  </p>

                  <div className="bg-cyber-card-light/40 border border-cyber-border rounded-lg p-4">
                    <h4 className="text-xs font-display font-bold text-white mb-1">Aegis Recommendation</h4>
                    <p className="text-xs text-slate-300 font-sans">{result.recommendations}</p>
                  </div>
                </div>

                {/* Audit Checklist details */}
                <div className="glass-panel p-6 rounded-xl border border-cyber-border">
                  <h3 className="font-display font-bold text-md text-white mb-4">Check Verification Logs</h3>
                  
                  <div className="grid sm:grid-cols-2 gap-4 text-xs">
                    
                    {/* Contract verified */}
                    <div className="flex items-start gap-3 p-3 bg-cyber-bg/40 border border-cyber-border rounded-lg">
                      {result.is_contract_verified ? (
                        <Check className="h-4 w-4 text-cyber-green shrink-0 mt-0.5" />
                      ) : (
                        <X className="h-4 w-4 text-cyber-red shrink-0 mt-0.5" />
                      )}
                      <div>
                        <p className="font-semibold text-white">Source Verification</p>
                        <p className="text-[10px] text-slate-400 mt-0.5">
                          {result.is_contract_verified ? 'Verified on Etherscan' : 'Unverified bytecode'}
                        </p>
                      </div>
                    </div>

                    {/* Liquidity Locked */}
                    <div className="flex items-start gap-3 p-3 bg-cyber-bg/40 border border-cyber-border rounded-lg">
                      {result.check_details.liquidity_locked_pct > 50.0 ? (
                        <Check className="h-4 w-4 text-cyber-green shrink-0 mt-0.5" />
                      ) : (
                        <X className="h-4 w-4 text-cyber-red shrink-0 mt-0.5" />
                      )}
                      <div>
                        <p className="font-semibold text-white">Liquidity Lock</p>
                        <p className="text-[10px] text-slate-400 mt-0.5">
                          {result.check_details.liquidity_locked_pct}% pool capital locked
                        </p>
                      </div>
                    </div>

                    {/* Ownership renounced */}
                    <div className="flex items-start gap-3 p-3 bg-cyber-bg/40 border border-cyber-border rounded-lg">
                      {result.check_details.is_renounced_ownership ? (
                        <Check className="h-4 w-4 text-cyber-green shrink-0 mt-0.5" />
                      ) : (
                        <AlertTriangle className="h-4 w-4 text-cyber-yellow shrink-0 mt-0.5" />
                      )}
                      <div>
                        <p className="font-semibold text-white">Ownership Status</p>
                        <p className="text-[10px] text-slate-400 mt-0.5">
                          {result.check_details.is_renounced_ownership ? 'Creator has renounced' : 'Creator retains keys'}
                        </p>
                      </div>
                    </div>

                    {/* Holder Distribution */}
                    <div className="flex items-start gap-3 p-3 bg-cyber-bg/40 border border-cyber-border rounded-lg">
                      {result.check_details.top_holders_pct < 40.0 ? (
                        <Check className="h-4 w-4 text-cyber-green shrink-0 mt-0.5" />
                      ) : (
                        <AlertTriangle className="h-4 w-4 text-cyber-yellow shrink-0 mt-0.5" />
                      )}
                      <div>
                        <p className="font-semibold text-white">Supply Accumulation</p>
                        <p className="text-[10px] text-slate-400 mt-0.5">
                          Top 10 holders accumulate {result.check_details.top_holders_pct}%
                        </p>
                      </div>
                    </div>

                  </div>
                </div>

              </div>

            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </DashboardLayout>
  );
};

export default TokenAnalyzer;
