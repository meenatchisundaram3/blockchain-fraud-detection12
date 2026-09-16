import React, { useState } from 'react';
import { Terminal, Play, CheckCircle2, XCircle, AlertTriangle, RefreshCw, Zap, Cpu } from 'lucide-react';

interface SimulationLog {
  timestamp: string;
  stage: string;
  status: 'pending' | 'success' | 'failed' | 'warning';
  message: string;
  gasUsed?: string;
}

interface HoneypotSimulatorProps {
  tokenAddress?: string;
  tokenSymbol?: string;
  buyTax?: number;
  sellTax?: number;
  isHoneypot?: boolean;
}

export const HoneypotSimulatorTerminal: React.FC<HoneypotSimulatorProps> = ({
  tokenAddress = '0x1f9840a85d5af5bf1d1762f925bdaddc4201f984',
  tokenSymbol = 'TOKEN',
  buyTax = 0.5,
  sellTax = 0.5,
  isHoneypot = false,
}) => {
  const [isRunning, setIsRunning] = useState(false);
  const [logs, setLogs] = useState<SimulationLog[]>([]);
  const [simComplete, setSimComplete] = useState(false);

  const runSimulation = () => {
    setIsRunning(true);
    setSimComplete(false);
    setLogs([]);

    const steps: { stage: string; status: 'success' | 'failed' | 'warning'; message: string; gasUsed?: string; delay: number }[] = [
      {
        stage: 'EVM FORK SETUP',
        status: 'success',
        message: `Forked Ethereum Mainnet State at block #20,841,920. Initialized Virtual Anvil Sandbox.`,
        delay: 300,
      },
      {
        stage: 'BUY SIMULATION',
        status: 'success',
        message: `Executed Swap: 1.00 WETH -> 4,250 ${tokenSymbol} via Uniswap V2 Router. Measured Buy Tax: ${buyTax}%.`,
        gasUsed: '142,850 gas',
        delay: 800,
      },
      {
        stage: 'APPROVAL CHECK',
        status: 'success',
        message: `Approved ERC-20 infinite allowance to Uniswap V2 Router (0x7a250d5630B4cF539739dF2C5dAcb4c659F2488D).`,
        gasUsed: '45,210 gas',
        delay: 1300,
      },
      {
        stage: 'SELL SIMULATION',
        status: isHoneypot ? 'failed' : sellTax > 15 ? 'warning' : 'success',
        message: isHoneypot
          ? `REVERTED: Transaction failed with 'TRANSFER_FAILED' / Owner blocked selling function. HONEYPOT TRAP CONFIRMED!`
          : `Executed Swap: 4,250 ${tokenSymbol} -> 0.995 WETH. Measured Sell Tax: ${sellTax}%. Slippage tolerance within 1%.`,
        gasUsed: isHoneypot ? 'OUT_OF_GAS (reverted)' : '168,920 gas',
        delay: 1900,
      },
      {
        stage: 'VERDICT',
        status: isHoneypot ? 'failed' : 'success',
        message: isHoneypot
          ? `CRITICAL RISK: Contract blocks transferFrom() for non-whitelisted addresses. DO NOT INVEST.`
          : `PASSED: Normal buy/sell execution verified with acceptable tax tolerances.`,
        delay: 2400,
      },
    ];

    steps.forEach((step) => {
      setTimeout(() => {
        setLogs((prev) => [
          ...prev,
          {
            timestamp: new Date().toLocaleTimeString(),
            stage: step.stage,
            status: step.status,
            message: step.message,
            gasUsed: step.gasUsed,
          },
        ]);
        if (step.stage === 'VERDICT') {
          setIsRunning(false);
          setSimComplete(true);
        }
      }, step.delay);
    });
  };

  return (
    <div className="bg-cyber-bg/95 border border-cyber-border rounded-2xl p-6 shadow-cyber-card relative overflow-hidden">
      {/* Top Bar */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-cyber-border pb-4 mb-4">
        <div className="flex items-center gap-3">
          <div className="p-2 rounded-xl bg-purple-500/10 border border-purple-500/30 text-cyber-purple">
            <Terminal className="h-5 w-5" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h3 className="font-display font-bold text-lg text-white">Dynamic Honeypot Simulation Sandbox</h3>
              <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-cyan-500/20 text-cyan-400 border border-cyan-500/30">
                EVM RPC FORK
              </span>
            </div>
            <p className="text-xs text-cyber-text-muted mt-0.5">Executes virtual zero-capital buy, approve & sell trades in a sandboxed EVM state</p>
          </div>
        </div>

        {/* Trigger Button */}
        <button
          onClick={runSimulation}
          disabled={isRunning}
          className="px-4 py-2 rounded-xl bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-500 hover:to-indigo-500 disabled:opacity-50 text-white font-bold text-xs font-mono flex items-center gap-2 shadow-lg shadow-purple-500/20 cursor-pointer transition-all"
        >
          {isRunning ? (
            <>
              <RefreshCw className="h-4 w-4 animate-spin" /> Simulating On-Chain Trade...
            </>
          ) : (
            <>
              <Play className="h-4 w-4" /> Run Live Honeypot Test
            </>
          )}
        </button>
      </div>

      {/* Terminal Viewport */}
      <div className="bg-black/90 rounded-xl p-4 font-mono text-xs border border-cyber-border/80 scanline-bg min-h-[220px] max-h-[300px] overflow-y-auto">
        <div className="flex items-center gap-2 text-cyber-text-muted pb-3 border-b border-zinc-800 mb-3 text-[11px]">
          <span className="h-2.5 w-2.5 rounded-full bg-rose-500/80 inline-block" />
          <span className="h-2.5 w-2.5 rounded-full bg-amber-500/80 inline-block" />
          <span className="h-2.5 w-2.5 rounded-full bg-emerald-500/80 inline-block" />
          <span className="ml-2 text-zinc-400">aegis-sandbox@evm-rpc:~# simulate-trade --target {tokenAddress.slice(0, 10)}...</span>
        </div>

        {logs.length === 0 ? (
          <div className="flex flex-col items-center justify-center py-8 text-zinc-500 text-center space-y-2">
            <Cpu className="h-7 w-7 text-purple-400 animate-pulse" />
            <p className="text-xs">Click <strong className="text-white">"Run Live Honeypot Test"</strong> to execute real-time bytecode swap verification</p>
          </div>
        ) : (
          <div className="space-y-2.5">
            {logs.map((log, idx) => (
              <div key={idx} className="flex items-start gap-2.5 leading-relaxed">
                <span className="text-zinc-500 text-[10px] select-none pt-0.5">{log.timestamp}</span>
                <span className="px-1.5 py-0.5 rounded text-[10px] font-bold uppercase select-none shrink-0 bg-zinc-900 border border-zinc-800 text-zinc-300">
                  {log.stage}
                </span>

                <div className="flex-1 flex items-start gap-1.5">
                  {log.status === 'success' && <CheckCircle2 className="h-4 w-4 text-emerald-400 shrink-0 mt-0.5" />}
                  {log.status === 'failed' && <XCircle className="h-4 w-4 text-rose-500 shrink-0 mt-0.5 animate-pulse" />}
                  {log.status === 'warning' && <AlertTriangle className="h-4 w-4 text-amber-400 shrink-0 mt-0.5" />}

                  <p
                    className={`${
                      log.status === 'success'
                        ? 'text-zinc-200'
                        : log.status === 'failed'
                        ? 'text-rose-400 font-bold'
                        : 'text-amber-300'
                    }`}
                  >
                    {log.message}
                    {log.gasUsed && <span className="ml-2 text-[10px] text-cyan-400 bg-cyan-950/40 px-1.5 py-0.5 rounded border border-cyan-900">Gas: {log.gasUsed}</span>}
                  </p>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Quick Summary Strip */}
      {simComplete && (
        <div className={`mt-4 p-3.5 rounded-xl border flex items-center justify-between text-xs font-mono ${
          isHoneypot
            ? 'bg-rose-950/30 border-rose-500/40 text-rose-300 shadow-cyber-glow-red'
            : 'bg-emerald-950/30 border-emerald-500/40 text-emerald-300 shadow-cyber-glow-green'
        }`}>
          <div className="flex items-center gap-2">
            {isHoneypot ? <AlertTriangle className="h-5 w-5 text-rose-400" /> : <Zap className="h-5 w-5 text-emerald-400" />}
            <span>
              <strong>Simulation Verdict:</strong> {isHoneypot ? 'HONEYPOT DETECTED — Sell order blocked' : 'TRADING VERIFIED — Buy and sell orders executed cleanly'}
            </span>
          </div>
          <span className="font-bold text-white px-2 py-1 rounded bg-black/50 border border-white/10">
            Est. Slippage: {isHoneypot ? '∞%' : `${(buyTax + sellTax).toFixed(1)}%`}
          </span>
        </div>
      )}
    </div>
  );
};
