import React, { useState, useEffect } from 'react';
import { Shield, AlertTriangle, Activity, Radio, Layers } from 'lucide-react';
import { useNavigate } from 'react-router-dom';

interface ThreatBlip {
  id: string;
  name: string;
  symbol: string;
  address: string;
  chain: string;
  riskScore: number;
  threatType: string;
  angle: number; // in degrees
  distance: number; // percentage from center
}

const INITIAL_BLIPS: ThreatBlip[] = [
  { id: '1', name: 'Squid Game V2', symbol: 'SQUID2', address: '0x87233f86e88e1781298d00236a6a9b40098f9823', chain: 'ETH', riskScore: 98, threatType: 'HONEYPOT (99% TAX)', angle: 45, distance: 75 },
  { id: '2', name: 'Uniswap Protocol', symbol: 'UNI', address: '0x1f9840a85d5af5bf1d1762f925bdaddc4201f984', chain: 'ETH', riskScore: 12, threatType: 'VERIFIED SAFE', angle: 160, distance: 30 },
  { id: '3', name: 'SafeMoon Mega', symbol: 'SAFEM', address: '0x5998a0028e120199182310238128312093812039', chain: 'BSC', riskScore: 78, threatType: 'RUG PULL DANGER', angle: 280, distance: 82 },
  { id: '4', name: 'Chainlink Token', symbol: 'LINK', address: '0x514910771af9ca656af840dff83e8264ecf986ca', chain: 'ETH', riskScore: 8, threatType: 'VERIFIED SAFE', angle: 210, distance: 25 },
  { id: '5', name: 'PepeDrain Vault', symbol: 'PEPED', address: '0x9918239018230918230918230918230918230918', chain: 'BASE', riskScore: 92, threatType: 'UNLOCKED LIQUIDITY', angle: 330, distance: 68 },
];

export const ThreatRadar: React.FC = () => {
  const navigate = useNavigate();
  const [selectedBlip, setSelectedBlip] = useState<ThreatBlip | null>(INITIAL_BLIPS[0]);
  const [activeBlips, setActiveBlips] = useState<ThreatBlip[]>(INITIAL_BLIPS);

  // Simulated live on-chain radar telemetry updates
  useEffect(() => {
    const interval = setInterval(() => {
      setActiveBlips((prev) =>
        prev.map((b) => ({
          ...b,
          angle: (b.angle + 0.5) % 360,
        }))
      );
    }, 100);
    return () => clearInterval(interval);
  }, []);

  const handleBlipClick = (blip: ThreatBlip) => {
    setSelectedBlip(blip);
  };

  const handleInspect = (address: string) => {
    navigate(`/token-analyzer?address=${address}`);
  };

  return (
    <div className="glass-panel p-6 rounded-2xl border border-cyber-border shadow-cyber-card relative overflow-hidden">
      {/* Background cyber accent glow */}
      <div className="absolute top-0 right-0 w-64 h-64 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" />
      <div className="absolute bottom-0 left-0 w-64 h-64 bg-purple-500/10 rounded-full blur-3xl pointer-events-none" />

      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-6 border-b border-cyber-border/60 pb-4">
        <div className="flex items-center gap-3">
          <div className="p-2.5 rounded-xl bg-cyan-500/10 border border-cyan-500/30 text-cyber-cyan shadow-cyber-glow-cyan animate-pulse">
            <Radio className="h-5 w-5 text-cyan-400" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h3 className="font-display font-bold text-lg text-white">Live On-Chain Threat Radar</h3>
              <span className="px-2 py-0.5 rounded-full text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-400 border border-emerald-500/40 animate-cyber-pulse flex items-center gap-1">
                <span className="h-1.5 w-1.5 rounded-full bg-emerald-400"></span> ACTIVE SCANNING
              </span>
            </div>
            <p className="text-xs text-cyber-text-muted mt-0.5">Real-time autonomous threat detection across Ethereum, BSC, Polygon, Arbitrum & Base</p>
          </div>
        </div>

        {/* Quick Legend */}
        <div className="flex items-center gap-4 text-xs font-mono">
          <span className="flex items-center gap-1.5 text-emerald-400">
            <span className="h-2 w-2 rounded-full bg-emerald-400"></span> Safe (&lt;40)
          </span>
          <span className="flex items-center gap-1.5 text-amber-400">
            <span className="h-2 w-2 rounded-full bg-amber-400"></span> Suspicious (40-74)
          </span>
          <span className="flex items-center gap-1.5 text-rose-400">
            <span className="h-2 w-2 rounded-full bg-rose-500 animate-ping"></span> Critical (&gt;75)
          </span>
        </div>
      </div>

      {/* Main Grid: Radar Screen (Left) & Threat Intelligence Dossier (Right) */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-center">
        {/* Radar Viewport */}
        <div className="lg:col-span-7 flex justify-center items-center py-4">
          <div className="relative w-72 h-72 sm:w-88 sm:h-88 rounded-full border-2 border-cyan-500/30 bg-cyber-bg/90 shadow-[0_0_50px_rgba(6,182,212,0.15)] flex items-center justify-center overflow-hidden">
            {/* Concentric Rings */}
            <div className="absolute inset-4 rounded-full border border-cyan-500/20" />
            <div className="absolute inset-14 rounded-full border border-cyan-500/20" />
            <div className="absolute inset-24 rounded-full border border-cyan-500/20" />
            <div className="absolute inset-36 rounded-full border border-cyan-500/20" />

            {/* Crosshairs */}
            <div className="absolute inset-0 flex items-center justify-center">
              <div className="w-full h-[1px] bg-cyan-500/20" />
            </div>
            <div className="absolute inset-0 flex items-center justify-center">
              <div className="h-full w-[1px] bg-cyan-500/20" />
            </div>

            {/* Rotating Radar Sweep Cone */}
            <div
              className="absolute inset-0 animate-radar pointer-events-none"
              style={{
                background: 'conic-gradient(from 0deg, rgba(6, 182, 212, 0.4) 0deg, rgba(6, 182, 212, 0) 60deg, transparent 60deg, transparent 360deg)',
              }}
            />

            {/* Center Hub */}
            <div className="absolute h-4 w-4 rounded-full bg-cyan-400 border-2 border-white shadow-[0_0_15px_#06b6d4] z-10" />

            {/* Interactive Threat Blips */}
            {activeBlips.map((blip) => {
              const rad = (blip.angle * Math.PI) / 180;
              const radiusPercent = (blip.distance / 100) * 42; // max radius inside circle
              const x = 50 + radiusPercent * Math.cos(rad);
              const y = 50 + radiusPercent * Math.sin(rad);

              const isSelected = selectedBlip?.id === blip.id;
              const isDanger = blip.riskScore >= 75;
              const isSafe = blip.riskScore < 40;

              return (
                <button
                  key={blip.id}
                  onClick={() => handleBlipClick(blip)}
                  style={{ top: `${y}%`, left: `${x}%` }}
                  className={`absolute -translate-x-1/2 -translate-y-1/2 group cursor-pointer transition-transform hover:scale-150 z-20 focus:outline-none`}
                  title={`${blip.name} (${blip.symbol}) - Risk: ${blip.riskScore}/100`}
                >
                  <div className="relative">
                    {/* Outer Ripple */}
                    <div
                      className={`absolute -inset-1.5 rounded-full opacity-75 animate-ping ${
                        isDanger ? 'bg-rose-500' : isSafe ? 'bg-emerald-400' : 'bg-amber-400'
                      }`}
                    />
                    {/* Core Blip */}
                    <div
                      className={`h-3.5 w-3.5 rounded-full border-2 border-white shadow-lg flex items-center justify-center ${
                        isDanger ? 'bg-rose-600' : isSafe ? 'bg-emerald-500' : 'bg-amber-500'
                      } ${isSelected ? 'ring-4 ring-cyan-400 scale-125' : ''}`}
                    />
                    {/* Hover Tooltip Label */}
                    <span className="absolute left-1/2 -translate-x-1/2 -bottom-5 px-1.5 py-0.5 rounded bg-black/90 border border-cyber-border text-[9px] font-mono text-white whitespace-nowrap opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none">
                      {blip.symbol} ({blip.riskScore})
                    </span>
                  </div>
                </button>
              );
            })}
          </div>
        </div>

        {/* Selected Threat Intelligence Card */}
        <div className="lg:col-span-5 bg-cyber-bg/80 border border-cyber-border p-5 rounded-xl shadow-inner flex flex-col justify-between h-full min-h-[320px]">
          {selectedBlip ? (
            <div className="space-y-4">
              <div className="flex items-center justify-between border-b border-cyber-border pb-3">
                <div>
                  <span className="text-[10px] font-mono text-cyan-400 uppercase tracking-widest">Selected Target</span>
                  <h4 className="font-display font-extrabold text-xl text-white">{selectedBlip.name}</h4>
                </div>
                <span
                  className={`px-3 py-1 rounded-full text-xs font-mono font-bold border ${
                    selectedBlip.riskScore >= 75
                      ? 'bg-rose-500/20 text-rose-400 border-rose-500/40 shadow-cyber-glow-red'
                      : selectedBlip.riskScore < 40
                      ? 'bg-emerald-500/20 text-emerald-400 border-emerald-500/40 shadow-cyber-glow-green'
                      : 'bg-amber-500/20 text-amber-400 border-amber-500/40'
                  }`}
                >
                  {selectedBlip.riskScore >= 75 ? 'CRITICAL SCAM' : selectedBlip.riskScore < 40 ? 'VERIFIED SAFE' : 'SUSPICIOUS'}
                </span>
              </div>

              {/* Risk Gauge Bar */}
              <div>
                <div className="flex justify-between text-xs font-mono mb-1">
                  <span className="text-cyber-text-muted">AI Threat Score</span>
                  <span className={`font-bold ${selectedBlip.riskScore >= 75 ? 'text-rose-400' : selectedBlip.riskScore < 40 ? 'text-emerald-400' : 'text-amber-400'}`}>
                    {selectedBlip.riskScore} / 100
                  </span>
                </div>
                <div className="w-full bg-cyber-card-light h-2.5 rounded-full overflow-hidden border border-cyber-border/40">
                  <div
                    className={`h-full transition-all duration-700 ${
                      selectedBlip.riskScore >= 75
                        ? 'bg-gradient-to-r from-amber-500 to-rose-600'
                        : selectedBlip.riskScore < 40
                        ? 'bg-gradient-to-r from-teal-500 to-emerald-500'
                        : 'bg-gradient-to-r from-yellow-500 to-amber-500'
                    }`}
                    style={{ width: `${selectedBlip.riskScore}%` }}
                  />
                </div>
              </div>

              {/* Threat Matrix Details */}
              <div className="grid grid-cols-2 gap-2.5 text-xs font-mono">
                <div className="bg-cyber-card p-2.5 rounded-lg border border-cyber-border">
                  <span className="text-cyber-text-muted block text-[10px]">Symbol / Network</span>
                  <span className="font-bold text-white flex items-center gap-1.5 mt-0.5">
                    <Layers className="h-3.5 w-3.5 text-cyan-400" /> {selectedBlip.symbol} ({selectedBlip.chain})
                  </span>
                </div>
                <div className="bg-cyber-card p-2.5 rounded-lg border border-cyber-border">
                  <span className="text-cyber-text-muted block text-[10px]">Identified Pattern</span>
                  <span className="font-bold text-rose-400 flex items-center gap-1 mt-0.5 truncate">
                    <AlertTriangle className="h-3.5 w-3.5 text-rose-400" /> {selectedBlip.threatType}
                  </span>
                </div>
              </div>

              {/* Contract Address */}
              <div className="bg-cyber-card p-2.5 rounded-lg border border-cyber-border">
                <span className="text-cyber-text-muted block text-[10px] font-mono">Smart Contract Hash</span>
                <span className="font-mono text-[11px] text-cyan-300 truncate block mt-0.5">{selectedBlip.address}</span>
              </div>

              {/* Action Button */}
              <button
                onClick={() => handleInspect(selectedBlip.address)}
                className="w-full py-2.5 px-4 rounded-xl bg-gradient-to-r from-indigo-600 to-cyan-600 hover:from-indigo-500 hover:to-cyan-500 text-white font-bold text-xs tracking-wide shadow-lg shadow-cyan-500/20 transition-all flex items-center justify-center gap-2 cursor-pointer"
              >
                <Shield className="h-4 w-4" /> Run Deep Audit & Export PDF Dossier
              </button>
            </div>
          ) : (
            <div className="flex flex-col items-center justify-center h-full text-center p-6 text-cyber-text-muted">
              <Activity className="h-8 w-8 text-cyan-400 animate-spin mb-2" />
              <p className="text-xs font-mono">Click any blip on the radar to inspect threat vector</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
