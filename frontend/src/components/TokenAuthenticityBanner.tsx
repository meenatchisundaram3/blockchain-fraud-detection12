import React from 'react';
import { 
  ShieldCheck, ShieldAlert, ShieldX, Fingerprint, Lock, 
  Unlock, AlertTriangle, CheckCircle2
} from 'lucide-react';
import { motion } from 'framer-motion';

export interface AuthenticityData {
  verdict: 'VERIFIED_ORIGINAL' | 'COUNTERFEIT_IMPOSTER' | 'COMMUNITY_ORIGINAL' | 'HIGH_RISK_SUSPECT' | 'UNVERIFIED_INDEPENDENT';
  badge_label: string;
  badge_color: 'green' | 'red' | 'cyan' | 'amber';
  is_counterfeit: boolean;
  confidence_pct: number;
  clone_similarity_pct: number;
  registry_match?: string;
  analysis_reasons: string[];
  zero_day_signals: {
    is_name_spoofed?: boolean;
    honeypot_sandbox: string;
    liquidity_lock_tier: string;
    deployer_reputation: string;
  };
}

interface TokenAuthenticityBannerProps {
  authenticity?: AuthenticityData;
  tokenName?: string;
  tokenSymbol?: string;
  tokenAddress?: string;
}

export const TokenAuthenticityBanner: React.FC<TokenAuthenticityBannerProps> = ({
  authenticity,
  tokenName = 'Asset',
  tokenSymbol = 'TOKEN',
  tokenAddress = ''
}) => {
  if (!authenticity) return null;

  const isOriginal = authenticity.verdict === 'VERIFIED_ORIGINAL' || authenticity.verdict === 'COMMUNITY_ORIGINAL';
  const isCounterfeit = authenticity.verdict === 'COUNTERFEIT_IMPOSTER';

  return (
    <motion.div
      initial={{ opacity: 0, y: -10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      className={`rounded-xl border p-4 sm:p-5 mb-6 relative overflow-hidden backdrop-blur-md ${
        isCounterfeit
          ? 'bg-rose-950/30 border-rose-500/60 shadow-[0_0_25px_rgba(244,63,94,0.2)]'
          : isOriginal
          ? 'bg-emerald-950/20 border-emerald-500/50 shadow-[0_0_25px_rgba(16,185,129,0.15)]'
          : 'bg-amber-950/20 border-amber-500/50 shadow-[0_0_25px_rgba(245,158,11,0.15)]'
      }`}
    >
      {/* Top Banner Row */}
      <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 pb-4 border-b border-cyber-border/60">
        <div className="flex items-center gap-3">
          <div className={`p-2.5 rounded-xl border flex items-center justify-center ${
            isCounterfeit 
              ? 'bg-rose-500/20 border-rose-500 text-rose-400'
              : isOriginal
              ? 'bg-emerald-500/20 border-emerald-500 text-emerald-400'
              : 'bg-amber-500/20 border-amber-500 text-amber-400'
          }`}>
            {isCounterfeit ? (
              <ShieldX className="h-6 w-6 animate-pulse" />
            ) : isOriginal ? (
              <ShieldCheck className="h-6 w-6" />
            ) : (
              <ShieldAlert className="h-6 w-6" />
            )}
          </div>
          <div>
            <div className="flex items-center gap-2 flex-wrap">
              <span className={`text-[10px] font-mono uppercase tracking-wider font-bold px-2 py-0.5 rounded-full border ${
                isCounterfeit
                  ? 'bg-rose-500/10 text-rose-400 border-rose-500/40'
                  : isOriginal
                  ? 'bg-emerald-500/10 text-emerald-400 border-emerald-500/40'
                  : 'bg-amber-500/10 text-amber-400 border-amber-500/40'
              }`}>
                {authenticity.badge_label}
              </span>
              <span className="text-[11px] font-mono text-slate-400">
                Confidence: <strong className="text-white">{authenticity.confidence_pct}%</strong>
              </span>
            </div>
            <h3 className="text-base sm:text-lg font-display font-bold text-white mt-0.5">
              {isCounterfeit ? (
                <span className="text-rose-400">Warning: Counterfeit Clone Detected!</span>
              ) : isOriginal ? (
                <span className="text-emerald-400">Authentic Token Identity Confirmed</span>
              ) : (
                <span className="text-amber-400">Independent Zero-Day Token Launch</span>
              )}
            </h3>
            <p className="text-xs text-slate-400 font-mono mt-0.5">
              Target: <span className="text-slate-200 font-bold">{tokenName} ({tokenSymbol})</span>
              {tokenAddress && <span className="text-slate-500 ml-1.5 hidden sm:inline">[{tokenAddress.slice(0, 8)}...{tokenAddress.slice(-6)}]</span>}
            </p>
          </div>
        </div>

        {/* Registry Match Pill */}
        <div className="flex items-center gap-2 text-xs font-mono px-3 py-1.5 rounded-lg bg-cyber-bg/80 border border-cyber-border">
          <Fingerprint className="h-4 w-4 text-cyber-cyan" />
          <span className="text-slate-300">
            {authenticity.registry_match || 'Community Launch'}
          </span>
        </div>
      </div>

      {/* 4 Zero-Day Verification Signals */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 my-4">
        <div className="bg-cyber-bg/60 p-3 rounded-lg border border-cyber-border/70">
          <span className="text-[10px] font-mono text-slate-400 uppercase block mb-1">Honeypot Sandbox</span>
          <div className="flex items-center gap-1.5 text-xs font-bold font-mono">
            {authenticity.zero_day_signals.honeypot_sandbox.includes('PASSED') ? (
              <CheckCircle2 className="h-4 w-4 text-emerald-400 shrink-0" />
            ) : (
              <AlertTriangle className="h-4 w-4 text-rose-400 shrink-0" />
            )}
            <span className={authenticity.zero_day_signals.honeypot_sandbox.includes('PASSED') ? 'text-emerald-400' : 'text-rose-400'}>
              {authenticity.zero_day_signals.honeypot_sandbox}
            </span>
          </div>
        </div>

        <div className="bg-cyber-bg/60 p-3 rounded-lg border border-cyber-border/70">
          <span className="text-[10px] font-mono text-slate-400 uppercase block mb-1">DEX Liquidity Lock</span>
          <div className="flex items-center gap-1.5 text-xs font-bold font-mono">
            {authenticity.zero_day_signals.liquidity_lock_tier.includes('LOCKED') ? (
              <Lock className="h-4 w-4 text-emerald-400 shrink-0" />
            ) : (
              <Unlock className="h-4 w-4 text-rose-400 shrink-0" />
            )}
            <span className={authenticity.zero_day_signals.liquidity_lock_tier.includes('LOCKED') ? 'text-emerald-400' : 'text-rose-400'}>
              {authenticity.zero_day_signals.liquidity_lock_tier}
            </span>
          </div>
        </div>

        <div className="bg-cyber-bg/60 p-3 rounded-lg border border-cyber-border/70">
          <span className="text-[10px] font-mono text-slate-400 uppercase block mb-1">Bytecode Similarity</span>
          <div className="flex items-center gap-1.5 text-xs font-bold font-mono text-cyber-cyan">
            <Fingerprint className="h-4 w-4 shrink-0" />
            <span>{authenticity.clone_similarity_pct}% Template Match</span>
          </div>
        </div>

        <div className="bg-cyber-bg/60 p-3 rounded-lg border border-cyber-border/70">
          <span className="text-[10px] font-mono text-slate-400 uppercase block mb-1">Deployer Provenance</span>
          <div className="text-xs font-bold font-mono text-slate-200 truncate">
            {authenticity.zero_day_signals.deployer_reputation}
          </div>
        </div>
      </div>

      {/* Explanation Points */}
      <div className="text-xs text-slate-300 space-y-1 mt-3 pt-3 border-t border-cyber-border/50">
        {authenticity.analysis_reasons.map((reason, idx) => (
          <div key={idx} className="flex items-start gap-2">
            <span className="text-cyber-cyan mt-0.5">•</span>
            <span>{reason}</span>
          </div>
        ))}
      </div>
    </motion.div>
  );
};
