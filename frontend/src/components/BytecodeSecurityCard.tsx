import React from 'react';
import { ShieldCheck, Cpu, Code2, AlertTriangle, Flame } from 'lucide-react';
import { motion } from 'framer-motion';

export interface BytecodeSecurityData {
  bytecode_present?: boolean;
  bytecode_length_bytes?: number;
  security_rating?: string;
  detected_threats?: string[];
  dangerous_opcodes?: Array<{
    opcode: string;
    hex: string;
    severity: string;
    description: string;
  }>;
  function_selectors?: Array<{
    selector: string;
    name: string;
    severity: string;
    category: string;
  }>;
  has_selfdestruct?: boolean;
  has_delegatecall?: boolean;
  summary?: string;
}

interface BytecodeSecurityCardProps {
  bytecodeSecurity?: BytecodeSecurityData;
}

export const BytecodeSecurityCard: React.FC<BytecodeSecurityCardProps> = ({ bytecodeSecurity }) => {
  if (!bytecodeSecurity || !bytecodeSecurity.bytecode_present) {
    return null;
  }

  const isCritical = bytecodeSecurity.security_rating?.includes('CRITICAL') || bytecodeSecurity.has_selfdestruct;
  const isHigh = bytecodeSecurity.security_rating?.includes('HIGH') || bytecodeSecurity.has_delegatecall;

  const getSeverityBadge = (severity: string) => {
    switch (severity.toUpperCase()) {
      case 'CRITICAL':
        return 'text-rose-400 bg-rose-500/10 border-rose-500/30';
      case 'HIGH':
        return 'text-amber-400 bg-amber-500/10 border-amber-500/30';
      default:
        return 'text-cyber-cyan bg-cyber-cyan/10 border-cyber-cyan/30';
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 15 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      className={`glass-panel p-6 rounded-2xl border relative overflow-hidden ${
        isCritical ? 'border-rose-500/40 bg-rose-950/10' :
        isHigh ? 'border-amber-500/40 bg-amber-950/10' : 'border-cyber-border'
      }`}
    >
      {/* Header */}
      <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 mb-5">
        <div className="flex items-center gap-3">
          <div className={`p-3 rounded-xl border ${
            isCritical ? 'bg-rose-500/20 text-rose-400 border-rose-500/30' :
            isHigh ? 'bg-amber-500/20 text-amber-400 border-amber-500/30' :
            'bg-cyber-cyan/10 text-cyber-cyan border-cyber-cyan/30'
          }`}>
            <Code2 className="h-6 w-6" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <span className="text-xs font-mono uppercase tracking-wider text-slate-400 font-bold">
                EVM Static Analysis Engine
              </span>
              <span className={`text-[10px] font-mono px-2 py-0.5 rounded-full border ${
                isCritical ? 'bg-rose-500/20 text-rose-400 border-rose-500/40' :
                isHigh ? 'bg-amber-500/20 text-amber-400 border-amber-500/40' :
                'bg-emerald-500/20 text-emerald-400 border-emerald-500/40'
              }`}>
                {bytecodeSecurity.security_rating?.replace(/_/g, ' ')}
              </span>
            </div>
            <h3 className="text-lg font-display font-extrabold text-white mt-1">
              Smart Contract Bytecode & Opcode Security Audit
            </h3>
          </div>
        </div>

        {/* Bytecode Size Counter */}
        <div className="flex items-center gap-3 bg-cyber-bg/80 px-4 py-2.5 rounded-xl border border-cyber-border">
          <Cpu className="h-4 w-4 text-slate-400" />
          <div className="text-right">
            <span className="text-[10px] font-mono text-slate-400 block uppercase">Compiled Size</span>
            <span className="text-sm font-mono font-bold text-white">
              {bytecodeSecurity.bytecode_length_bytes?.toLocaleString()} bytes
            </span>
          </div>
        </div>
      </div>

      {/* Summary Alert Pill */}
      <div className={`p-3.5 rounded-xl mb-5 flex items-start gap-3 border ${
        isCritical ? 'bg-rose-950/30 border-rose-500/30 text-rose-200' :
        isHigh ? 'bg-amber-950/30 border-amber-500/30 text-amber-200' :
        'bg-emerald-950/20 border-emerald-500/30 text-emerald-200'
      }`}>
        {isCritical ? (
          <Flame className="h-5 w-5 text-rose-400 shrink-0 mt-0.5" />
        ) : isHigh ? (
          <AlertTriangle className="h-5 w-5 text-amber-400 shrink-0 mt-0.5" />
        ) : (
          <ShieldCheck className="h-5 w-5 text-emerald-400 shrink-0 mt-0.5" />
        )}
        <p className="text-xs font-mono leading-relaxed">
          {bytecodeSecurity.summary}
        </p>
      </div>

      {/* 2-Column Grid: Opcodes & Function Signatures */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Dangerous Opcodes Detected */}
        <div className="bg-cyber-bg/60 p-4 rounded-xl border border-cyber-border">
          <div className="flex items-center justify-between mb-3 pb-2 border-b border-cyber-border/60">
            <span className="text-xs font-mono font-bold uppercase text-slate-300">
              Low-Level EVM Opcodes
            </span>
            <span className="text-[10px] font-mono text-slate-400">
              {bytecodeSecurity.dangerous_opcodes?.length || 0} flagged
            </span>
          </div>

          {bytecodeSecurity.dangerous_opcodes && bytecodeSecurity.dangerous_opcodes.length > 0 ? (
            <div className="space-y-2.5">
              {bytecodeSecurity.dangerous_opcodes.map((op, idx) => (
                <div key={idx} className="p-2.5 rounded-lg bg-cyber-bg border border-cyber-border/80">
                  <div className="flex items-center justify-between mb-1">
                    <span className="text-xs font-mono font-bold text-white flex items-center gap-1.5">
                      <code className="text-rose-400 bg-rose-500/10 px-1 rounded">{op.opcode}</code>
                      <span className="text-[10px] text-slate-400 font-normal">({op.hex})</span>
                    </span>
                    <span className={`text-[9px] font-mono font-bold px-1.5 py-0.5 rounded border ${getSeverityBadge(op.severity)}`}>
                      {op.severity}
                    </span>
                  </div>
                  <p className="text-[11px] text-slate-400 leading-tight">
                    {op.description}
                  </p>
                </div>
              ))}
            </div>
          ) : (
            <div className="py-4 text-center text-xs font-mono text-emerald-400/90">
              ✓ No malicious selfdestruct or delegatecall opcodes found.
            </div>
          )}
        </div>

        {/* Function Selectors & Threat Signatures */}
        <div className="bg-cyber-bg/60 p-4 rounded-xl border border-cyber-border">
          <div className="flex items-center justify-between mb-3 pb-2 border-b border-cyber-border/60">
            <span className="text-xs font-mono font-bold uppercase text-slate-300">
              Dispatch Table Signatures (4-byte)
            </span>
            <span className="text-[10px] font-mono text-slate-400">
              {bytecodeSecurity.function_selectors?.length || 0} identified
            </span>
          </div>

          {bytecodeSecurity.function_selectors && bytecodeSecurity.function_selectors.length > 0 ? (
            <div className="space-y-2">
              {bytecodeSecurity.function_selectors.map((sig, idx) => (
                <div key={idx} className="p-2 rounded-lg bg-cyber-bg border border-cyber-border/60 flex items-center justify-between gap-2">
                  <div className="min-w-0">
                    <code className="text-[11px] font-mono font-semibold text-cyber-cyan truncate block">
                      {sig.name}
                    </code>
                    <span className="text-[10px] font-mono text-slate-400">
                      {sig.category} · {sig.selector}
                    </span>
                  </div>
                  <span className={`text-[9px] font-mono font-bold px-1.5 py-0.5 rounded border shrink-0 ${getSeverityBadge(sig.severity)}`}>
                    {sig.severity}
                  </span>
                </div>
              ))}
            </div>
          ) : (
            <div className="py-4 text-center text-xs font-mono text-slate-400">
              Standard contract dispatch signatures. No privileged backdoors detected.
            </div>
          )}
        </div>
      </div>
    </motion.div>
  );
};
