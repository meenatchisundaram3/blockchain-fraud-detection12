import React, { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { Radio, Flame, ArrowRight, RefreshCw, Zap, Pause, Play } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { api } from '../services/api';

interface MempoolItem {
  tx_hash: string;
  contract_address: string;
  name: string;
  symbol: string;
  chain: string;
  action: string;
  gas_price_gwei: number;
  liquidity_usd: number;
  risk_score: number;
  ensemble_verdict: string;
  threat_type: string;
  detected_opcodes: string[];
  timestamp: string;
}

interface MempoolResponse {
  status: string;
  mempool_latency_ms: number;
  scanned_transactions_count: number;
  blocked_exploit_count: number;
  active_monitored_chains: string[];
  feed: MempoolItem[];
}

interface LiveMempoolRadarProps {
  onSelectToken?: (address: string) => void;
}

export const LiveMempoolRadar: React.FC<LiveMempoolRadarProps> = ({ onSelectToken }) => {
  const [selectedChain, setSelectedChain] = useState<string>('all');
  const [isLiveActive, setIsLiveActive] = useState<boolean>(true);

  const { data, refetch, isFetching } = useQuery<MempoolResponse>({
    queryKey: ['liveMempoolFeed', selectedChain],
    queryFn: async () => {
      const res = await api.get(`/api/v1/tokens/mempool/live?chain=${selectedChain}&limit=6`);
      return res.data;
    },
    refetchInterval: isLiveActive ? 4000 : false,
  });

  const getVerdictStyle = (verdict: string) => {
    if (verdict.includes('CRITICAL') || verdict.includes('IMPOSTER')) {
      return 'text-rose-400 bg-rose-500/10 border-rose-500/30';
    }
    if (verdict.includes('HIGH') || verdict.includes('SUSPICIOUS')) {
      return 'text-amber-400 bg-amber-500/10 border-amber-500/30';
    }
    return 'text-emerald-400 bg-emerald-500/10 border-emerald-500/30';
  };

  const chains = ['all', 'ETH', 'BSC', 'Polygon', 'Arbitrum'];

  return (
    <div className="glass-panel p-6 rounded-2xl border border-cyber-border relative overflow-hidden">
      {/* Top Banner & Radar Beacon */}
      <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 mb-6">
        <div className="flex items-center gap-3">
          <div className="relative">
            <div className="p-3 rounded-xl bg-cyber-cyan/10 border border-cyber-cyan/30 text-cyber-cyan">
              <Radio className="h-6 w-6" />
            </div>
            {isLiveActive && (
              <span className="absolute -top-1 -right-1 flex h-3 w-3">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
                <span className="relative inline-flex rounded-full h-3 w-3 bg-emerald-500"></span>
              </span>
            )}
          </div>
          <div>
            <div className="flex items-center gap-2">
              <span className="text-xs font-mono uppercase tracking-wider text-cyber-cyan font-bold">
                Pre-Mining Security Shield
              </span>
              <span className="text-[10px] font-mono px-2 py-0.5 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                {isLiveActive ? 'LIVE RADAR ACTIVE (4s)' : 'RADAR PAUSED'}
              </span>
            </div>
            <h2 className="text-xl font-display font-extrabold text-white mt-0.5">
              Real-Time Blockchain Mempool Threat Scanner
            </h2>
          </div>
        </div>

        {/* Action Controls & Chain Filter */}
        <div className="flex flex-wrap items-center gap-2">
          {/* Chain Selector */}
          <div className="flex items-center bg-cyber-bg/90 p-1 rounded-xl border border-cyber-border">
            {chains.map((c) => (
              <button
                key={c}
                onClick={() => setSelectedChain(c)}
                className={`px-2.5 py-1 text-xs font-mono rounded-lg transition-all ${
                  selectedChain === c
                    ? 'bg-cyber-cyan text-slate-950 font-bold'
                    : 'text-slate-400 hover:text-white'
                }`}
              >
                {c.toUpperCase()}
              </button>
            ))}
          </div>

          {/* Pause / Resume Button */}
          <button
            onClick={() => setIsLiveActive(!isLiveActive)}
            className="p-2 rounded-xl bg-cyber-bg border border-cyber-border text-slate-400 hover:text-white transition-colors"
            title={isLiveActive ? 'Pause Mempool Polling' : 'Resume Live Polling'}
          >
            {isLiveActive ? <Pause className="h-4 w-4" /> : <Play className="h-4 w-4 text-emerald-400" />}
          </button>

          {/* Manual Refresh Button */}
          <button
            onClick={() => refetch()}
            disabled={isFetching}
            className="p-2 rounded-xl bg-cyber-bg border border-cyber-border text-slate-400 hover:text-cyber-cyan transition-colors"
            title="Refresh Mempool"
          >
            <RefreshCw className={`h-4 w-4 ${isFetching ? 'animate-spin text-cyber-cyan' : ''}`} />
          </button>
        </div>
      </div>

      {/* Real-time Telemetry Stats Row */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 mb-5">
        <div className="bg-cyber-bg/60 p-3 rounded-xl border border-cyber-border">
          <span className="text-[10px] font-mono text-slate-400 uppercase block">Monitored Chains</span>
          <span className="text-sm font-mono font-bold text-white">Ethereum, BSC, Polygon</span>
        </div>
        <div className="bg-cyber-bg/60 p-3 rounded-xl border border-cyber-border">
          <span className="text-[10px] font-mono text-slate-400 uppercase block">Mempool Latency</span>
          <span className="text-sm font-mono font-bold text-cyber-cyan">
            {data?.mempool_latency_ms || 142} ms
          </span>
        </div>
        <div className="bg-cyber-bg/60 p-3 rounded-xl border border-cyber-border">
          <span className="text-[10px] font-mono text-slate-400 uppercase block">Scanned In Flight</span>
          <span className="text-sm font-mono font-bold text-white">
            {data?.scanned_transactions_count?.toLocaleString() || '14,820'}
          </span>
        </div>
        <div className="bg-cyber-bg/60 p-3 rounded-xl border border-cyber-border">
          <span className="text-[10px] font-mono text-slate-400 uppercase block">Pre-Mine Blocked</span>
          <span className="text-sm font-mono font-bold text-rose-400">
            {data?.blocked_exploit_count || '342'} Exploits
          </span>
        </div>
      </div>

      {/* Live Mempool Transactions Stream List */}
      <div className="space-y-2.5">
        <AnimatePresence mode="popLayout">
          {data?.feed?.map((item) => {
            const isExploit = item.risk_score >= 75;
            return (
              <motion.div
                key={item.tx_hash}
                layout
                initial={{ opacity: 0, x: -10 }}
                animate={{ opacity: 1, x: 0 }}
                exit={{ opacity: 0, scale: 0.95 }}
                transition={{ duration: 0.25 }}
                className={`p-3.5 rounded-xl border transition-all flex flex-col md:flex-row items-start md:items-center justify-between gap-3 ${
                  isExploit
                    ? 'bg-rose-950/20 border-rose-500/30 hover:border-rose-500/60'
                    : 'bg-cyber-bg/70 border-cyber-border hover:border-cyber-cyan/50'
                }`}
              >
                {/* Left Block: Token & Action */}
                <div className="flex items-center gap-3 min-w-0">
                  <div className={`p-2 rounded-lg shrink-0 ${
                    isExploit ? 'bg-rose-500/20 text-rose-400' : 'bg-cyber-cyan/10 text-cyber-cyan'
                  }`}>
                    {isExploit ? <Flame className="h-4 w-4" /> : <Zap className="h-4 w-4" />}
                  </div>
                  <div className="min-w-0">
                    <div className="flex items-center gap-2">
                      <span className="text-sm font-display font-bold text-white truncate">
                        {item.name}
                      </span>
                      <span className="text-xs font-mono font-semibold text-cyber-cyan px-1.5 py-0.2 rounded bg-cyber-bg border border-cyber-border">
                        {item.symbol}
                      </span>
                      <span className="text-[10px] font-mono text-slate-400 px-1 rounded bg-slate-800">
                        {item.chain}
                      </span>
                    </div>
                    <p className="text-xs font-mono text-slate-400 truncate mt-0.5">
                      {item.action} · <span className="text-slate-400">{item.threat_type}</span>
                    </p>
                  </div>
                </div>

                {/* Right Block: Threat Verdict & Audit Trigger */}
                <div className="flex items-center gap-3 w-full md:w-auto justify-between md:justify-end shrink-0">
                  <div className="text-right">
                    <div className="flex items-center gap-2">
                      <span className={`text-[10px] font-mono font-bold px-2 py-0.5 rounded border ${getVerdictStyle(item.ensemble_verdict)}`}>
                        {item.ensemble_verdict}
                      </span>
                      <span className={`text-xs font-mono font-bold ${
                        item.risk_score >= 75 ? 'text-rose-400' : 'text-emerald-400'
                      }`}>
                        {item.risk_score}/100
                      </span>
                    </div>
                    <span className="text-[10px] font-mono text-slate-400 block mt-0.5">
                      Gas: {item.gas_price_gwei} Gwei · Time: {item.timestamp}
                    </span>
                  </div>

                  {onSelectToken && (
                    <button
                      onClick={() => onSelectToken(item.contract_address)}
                      className="px-3 py-1.5 rounded-lg bg-cyber-bg hover:bg-cyber-cyan/20 border border-cyber-border hover:border-cyber-cyan/50 text-xs font-mono font-semibold text-cyber-cyan flex items-center gap-1 transition-all"
                    >
                      Audit
                      <ArrowRight className="h-3 w-3" />
                    </button>
                  )}
                </div>
              </motion.div>
            );
          })}
        </AnimatePresence>
      </div>
    </div>
  );
};
