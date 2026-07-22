import React, { useState } from 'react';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { Search, Loader2, Calendar, Activity, ShieldAlert, Check, X, AlertTriangle } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

import DashboardLayout from '../components/DashboardLayout';
import { api } from '../services/api';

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
  };
  ai_recommendation: string;
}

const WalletAnalyzer: React.FC = () => {
  const queryClient = useQueryClient();
  const [address, setAddress] = useState('');
  const [scanStep, setScanStep] = useState(0);

  const steps = [
    'Connecting RPC node tracker...',
    'Scanning wallet history logs...',
    'Tracing transaction funding source...',
    'Searching smart contract interactions...',
    'Performing behavioral forensics...',
  ];

  const mutation = useMutation<WalletAnalysisResponse, any, string>({
    mutationFn: async (targetAddress: string) => {
      setScanStep(0);
      const interval = setInterval(() => {
        setScanStep((prev) => (prev < 4 ? prev + 1 : prev));
      }, 500);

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

  const handleScan = (e: React.FormEvent) => {
    e.preventDefault();
    if (!address) return;
    mutation.mutate(address.trim());
  };

  const getScoreGlow = (score: number) => {
    if (score < 40) return 'shadow-cyber-glow-green border-cyber-green/50';
    if (score < 70) return 'shadow-cyber-glow-yellow border-cyber-yellow/50';
    return 'shadow-cyber-glow-red border-cyber-red/50';
  };

  const getRating = (score: number) => {
    if (score < 40) return { label: 'CLEAN PROFILE', text: 'Low risk behavior' };
    if (score < 70) return { label: 'SUSPICIOUS', text: 'Atypical operations logged' };
    return { label: 'HIGH RISK', text: 'Critical safety threats' };
  };

  const result = mutation.data;

  return (
    <DashboardLayout>
      <div className="flex flex-col gap-8 max-w-5xl mx-auto w-full">
        <div>
          <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white">Wallet Behavioral Auditor</h1>
          <p className="text-slate-400 text-xs mt-1">Audit wallet behavior, transactions velocity, creator relationships, and cyclic token distributions.</p>
        </div>

        {/* Input Card */}
        <div className="glass-panel p-6 rounded-xl border border-cyber-border">
          <form onSubmit={handleScan} className="flex flex-col md:flex-row gap-4 items-end">
            <div className="flex-1 w-full">
              <label className="block text-xs font-semibold uppercase tracking-wider text-slate-400 mb-2">
                Crypto Wallet Address (0x...)
              </label>
              <input
                type="text"
                required
                disabled={mutation.isPending}
                value={address}
                onChange={(e) => setAddress(e.target.value)}
                placeholder="0x9965A42D1C1B3A06B92451C2C90312F6C7D1B904"
                className="w-full bg-cyber-bg border border-cyber-border rounded-lg px-4 py-2.5 text-xs text-white focus:outline-none focus:border-cyber-purple font-mono transition-colors disabled:opacity-50"
              />
            </div>
            <button
              type="submit"
              disabled={mutation.isPending}
              className="w-full md:w-auto bg-cyber-purple hover:bg-purple-500 text-white font-bold px-6 py-2.5 rounded-lg text-xs flex items-center justify-center gap-2 transition-all shadow-cyber-glow-purple disabled:opacity-50 disabled:cursor-not-allowed shrink-0"
            >
              {mutation.isPending ? (
                <>
                  <Loader2 className="h-4 w-4 animate-spin" />
                  Auditing Wallet...
                </>
              ) : (
                <>
                  <Search className="h-4 w-4" />
                  Analyze Wallet
                </>
              )}
            </button>
          </form>

          {/* Pending Step Loader */}
          {mutation.isPending && (
            <div className="mt-6 border-t border-cyber-border pt-4 text-xs font-mono text-slate-400">
              <div className="flex items-center gap-3">
                <Loader2 className="h-4 w-4 text-cyber-purple animate-spin" />
                <span>{steps[scanStep]}</span>
              </div>
              <div className="w-full bg-cyber-card h-1.5 rounded-full overflow-hidden mt-3">
                <div 
                  className="bg-cyber-purple h-full transition-all duration-300"
                  style={{ width: `${(scanStep + 1) * 20}%` }}
                />
              </div>
            </div>
          )}

          {mutation.isError && (
            <div className="mt-6 bg-cyber-red/10 border border-cyber-red/40 rounded-lg p-3 text-xs text-cyber-red flex items-center gap-2">
              <AlertTriangle className="h-4 w-4 shrink-0" />
              {mutation.error?.response?.data?.detail || 'Audit request failed. Please check the wallet address.'}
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
                  <p className="text-xs text-slate-400 font-bold uppercase tracking-wider mb-4">Aegis Behavioral Index</p>
                  
                  {/* Gauge */}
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
                    result.risk_score < 70 ? 'bg-cyber-yellow/10 text-cyber-yellow' :
                    'bg-cyber-red/10 text-cyber-red'
                  }`}>
                    {getRating(result.risk_score).label}
                  </span>
                  <p className="text-[10px] text-slate-400 mt-2">{getRating(result.risk_score).text}</p>
                </div>

                {/* Audit totals Card */}
                <div className="glass-panel p-6 rounded-xl border border-cyber-border">
                  <h3 className="font-display font-bold text-sm text-white mb-4">Forensic Statistics</h3>
                  <div className="space-y-4">
                    <div className="flex items-center gap-3">
                      <Calendar className="h-4 w-4 text-cyber-purple" />
                      <div className="text-xs">
                        <p className="text-slate-400">Wallet Age</p>
                        <p className="font-bold text-white mt-0.5">{result.wallet_age_days} Days</p>
                      </div>
                    </div>
                    <div className="flex items-center gap-3">
                      <Activity className="h-4 w-4 text-cyber-cyan" />
                      <div className="text-xs">
                        <p className="text-slate-400">Total Audited Tx</p>
                        <p className="font-bold text-white mt-0.5">{result.tx_count.toLocaleString()} Transactions</p>
                      </div>
                    </div>
                    <div className="flex items-center gap-3">
                      <ShieldAlert className="h-4 w-4 text-cyber-red" />
                      <div className="text-xs">
                        <p className="text-slate-400">Suspicious Activities</p>
                        <p className="font-bold text-white mt-0.5">{result.suspicious_tx_count} Flagged</p>
                      </div>
                    </div>
                  </div>
                </div>
              </div>

              {/* Right Content Panels */}
              <div className="md:col-span-2 flex flex-col gap-6">
                
                {/* AI forensic analysis */}
                <div className="glass-panel p-6 rounded-xl border border-cyber-border">
                  <h3 className="font-display font-bold text-md text-white mb-3">AI Behavioral Auditing</h3>
                  <p className="text-xs text-slate-300 leading-relaxed font-sans mb-6">
                    {result.ai_recommendation}
                  </p>

                  <div className="bg-cyber-card-light/40 border border-cyber-border rounded-lg p-4 text-xs">
                    <div className="flex justify-between items-center">
                      <span className="text-slate-400">Primary Funding Origin</span>
                      <span className={`font-bold px-2 py-0.5 rounded ${
                        result.behaviors.funding_origin === 'Tornado Cash Mixer' ? 'bg-cyber-red/10 text-cyber-red border border-cyber-red/20' : 'text-cyber-cyan'
                      }`}>
                        {result.behaviors.funding_origin}
                      </span>
                    </div>
                  </div>
                </div>

                {/* Behavioral logs checklist */}
                <div className="glass-panel p-6 rounded-xl border border-cyber-border">
                  <h3 className="font-display font-bold text-md text-white mb-4">Anomaly Verification Checklist</h3>
                  <div className="space-y-4 text-xs">
                    
                    {/* Cyclic transfer */}
                    <div className="flex items-center justify-between border-b border-cyber-border/40 pb-3">
                      <div className="pr-4">
                        <p className="font-semibold text-slate-200">Cyclic Transfer Loops</p>
                        <p className="text-[10px] text-slate-400 mt-0.5">Detects wash-trading patterns and cyclic token movements.</p>
                      </div>
                      {result.behaviors.cyclic_transfers ? (
                        <div className="flex items-center gap-1.5 text-cyber-red bg-cyber-red/10 px-2 py-0.5 rounded border border-cyber-red/20 text-[10px] font-bold">
                          <X className="h-3 w-3" /> Flagged
                        </div>
                      ) : (
                        <div className="flex items-center gap-1.5 text-cyber-green bg-cyber-green/10 px-2 py-0.5 rounded border border-cyber-green/20 text-[10px] font-bold">
                          <Check className="h-3 w-3" /> Safe
                        </div>
                      )}
                    </div>

                    {/* High Tx Frequency */}
                    <div className="flex items-center justify-between border-b border-cyber-border/40 pb-3">
                      <div className="pr-4">
                        <p className="font-semibold text-slate-200">High Transaction Velocity</p>
                        <p className="text-[10px] text-slate-400 mt-0.5">Detects automated bot activity or massive burst volume events.</p>
                      </div>
                      {result.behaviors.high_tx_frequency ? (
                        <div className="flex items-center gap-1.5 text-cyber-yellow bg-cyber-yellow/10 px-2 py-0.5 rounded border border-cyber-yellow/20 text-[10px] font-bold">
                          <AlertTriangle className="h-3 w-3" /> High Speed
                        </div>
                      ) : (
                        <div className="flex items-center gap-1.5 text-cyber-green bg-cyber-green/10 px-2 py-0.5 rounded border border-cyber-green/20 text-[10px] font-bold">
                          <Check className="h-3 w-3" /> Normal
                        </div>
                      )}
                    </div>

                    {/* Blacklist check */}
                    <div className="flex items-center justify-between">
                      <div className="pr-4">
                        <p className="font-semibold text-slate-200">Hacker Blacklist Interactions</p>
                        <p className="text-[10px] text-slate-400 mt-0.5">Direct transfers with known malicious addresses or exploiters.</p>
                      </div>
                      {result.behaviors.blacklist_interactions ? (
                        <div className="flex items-center gap-1.5 text-cyber-red bg-cyber-red/10 px-2 py-0.5 rounded border border-cyber-red/20 text-[10px] font-bold">
                          <X className="h-3 w-3" /> Exploit Link
                        </div>
                      ) : (
                        <div className="flex items-center gap-1.5 text-cyber-green bg-cyber-green/10 px-2 py-0.5 rounded border border-cyber-green/20 text-[10px] font-bold">
                          <Check className="h-3 w-3" /> No Link
                        </div>
                      )}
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

export default WalletAnalyzer;
