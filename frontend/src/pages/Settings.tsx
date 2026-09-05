import React, { useState } from 'react';
import { Sliders, ToggleLeft, Globe, Check, Save } from 'lucide-react';
import DashboardLayout from '../components/DashboardLayout';

const Settings: React.FC = () => {
  const [safeThreshold, setSafeThreshold] = useState(40);
  const [dangerThreshold, setDangerThreshold] = useState(75);
  const [autoExportPdf, setAutoExportPdf] = useState(true);
  const [emailAlerts, setEmailAlerts] = useState(false);
  const [savedSuccess, setSavedSuccess] = useState(false);

  const handleSaveSettings = (e: React.FormEvent) => {
    e.preventDefault();
    setSavedSuccess(true);
    setTimeout(() => setSavedSuccess(false), 3000);
  };

  return (
    <DashboardLayout>
      <div className="flex flex-col gap-8 max-w-4xl">
        <div>
          <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white">System Settings & Preferences</h1>
          <p className="text-slate-400 text-xs mt-1">Configure your personal security boundaries, active RPC telemetry, and forensic preferences.</p>
        </div>

        {savedSuccess && (
          <div className="bg-cyber-green/10 border border-cyber-green/40 rounded-xl p-4 text-xs text-cyber-green flex items-center gap-2 animate-fadeIn">
            <Check className="h-4 w-4" /> Preferences updated successfully across session!
          </div>
        )}

        <form onSubmit={handleSaveSettings} className="space-y-6">
          {/* Audit threshold settings card */}
          <div className="glass-panel p-6 rounded-xl border border-cyber-border">
            <h3 className="font-display font-bold text-md text-white mb-4 flex items-center gap-2">
              <Sliders className="h-4 w-4 text-cyber-cyan" /> Vulnerability & Risk Boundaries
            </h3>
            <div className="space-y-6">
              <div>
                <div className="flex justify-between items-center mb-2">
                  <div>
                    <p className="text-xs font-semibold text-white">Clean Token Threshold (Safe Ceiling)</p>
                    <p className="text-[10px] text-slate-400">Tokens with a score below this boundary receive a Clean verdict.</p>
                  </div>
                  <span className="font-mono text-xs font-bold bg-cyber-green/10 border border-cyber-green/30 px-3 py-1 rounded text-cyber-green">
                    Score &lt; {safeThreshold}
                  </span>
                </div>
                <input
                  type="range"
                  min="20"
                  max="55"
                  value={safeThreshold}
                  onChange={(e) => setSafeThreshold(Number(e.target.value))}
                  className="w-full h-1.5 bg-slate-700 rounded-lg appearance-none cursor-pointer accent-cyber-green"
                />
              </div>

              <div>
                <div className="flex justify-between items-center mb-2">
                  <div>
                    <p className="text-xs font-semibold text-white">Critical Risk Threshold (Danger Floor)</p>
                    <p className="text-[10px] text-slate-400">Contracts scoring above this trigger high-risk security alerts.</p>
                  </div>
                  <span className="font-mono text-xs font-bold bg-cyber-red/10 border border-cyber-red/30 px-3 py-1 rounded text-cyber-red">
                    Score &ge; {dangerThreshold}
                  </span>
                </div>
                <input
                  type="range"
                  min="60"
                  max="90"
                  value={dangerThreshold}
                  onChange={(e) => setDangerThreshold(Number(e.target.value))}
                  className="w-full h-1.5 bg-slate-700 rounded-lg appearance-none cursor-pointer accent-cyber-red"
                />
              </div>
            </div>
          </div>

          {/* Network and RPC failover monitoring */}
          <div className="glass-panel p-6 rounded-xl border border-cyber-border">
            <h3 className="font-display font-bold text-md text-white mb-4 flex items-center gap-2">
              <Globe className="h-4 w-4 text-cyber-purple" /> Multi-Chain Node Providers
            </h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
              {[
                { name: 'BNB Smart Chain', status: 'Active (Failover Ready)', rpc: '3 Endpoints' },
                { name: 'Ethereum Mainnet', status: 'Active (Archive Synced)', rpc: '3 Endpoints' },
                { name: 'Polygon PoS', status: 'Active (Public Node)', rpc: '3 Endpoints' },
                { name: 'Arbitrum One', status: 'Active (L2 Fast Block)', rpc: '2 Endpoints' },
                { name: 'Base Mainnet', status: 'Active (L2 Fast Block)', rpc: '2 Endpoints' },
                { name: 'Solana RPC', status: 'Active (Mainnet-Beta)', rpc: 'Direct Cluster' },
              ].map((net, idx) => (
                <div key={idx} className="bg-cyber-card-light p-3 rounded-lg border border-cyber-border/60">
                  <div className="flex justify-between items-center">
                    <span className="text-xs font-bold text-white">{net.name}</span>
                    <span className="h-2 w-2 rounded-full bg-cyber-green animate-pulse"></span>
                  </div>
                  <p className="text-[10px] text-cyber-green font-mono mt-1">{net.status}</p>
                  <p className="text-[9px] text-slate-400 font-mono mt-0.5">{net.rpc}</p>
                </div>
              ))}
            </div>
          </div>

          {/* Forensic Workflow Preferences */}
          <div className="glass-panel p-6 rounded-xl border border-cyber-border">
            <h3 className="font-display font-bold text-md text-white mb-4 flex items-center gap-2">
              <ToggleLeft className="h-4 w-4 text-cyber-cyan" /> Forensic Workflow Preferences
            </h3>
            <div className="space-y-4">
              <div className="flex justify-between items-center border-b border-cyber-border pb-3">
                <div>
                  <p className="text-xs font-semibold text-white">Auto-Generate Executive PDF Dossier</p>
                  <p className="text-[10px] text-slate-400">Instantly render styled forensic PDF report on audit completion.</p>
                </div>
                <input
                  type="checkbox"
                  checked={autoExportPdf}
                  onChange={(e) => setAutoExportPdf(e.target.checked)}
                  className="h-4 w-4 rounded bg-cyber-bg border-cyber-border text-cyber-cyan focus:ring-0"
                />
              </div>

              <div className="flex justify-between items-center">
                <div>
                  <p className="text-xs font-semibold text-white">Watchlist Threat Email Dispatch</p>
                  <p className="text-[10px] text-slate-400">Send notifications if favorited tokens shift risk categories.</p>
                </div>
                <input
                  type="checkbox"
                  checked={emailAlerts}
                  onChange={(e) => setEmailAlerts(e.target.checked)}
                  className="h-4 w-4 rounded bg-cyber-bg border-cyber-border text-cyber-purple focus:ring-0"
                />
              </div>
            </div>
          </div>

          <button
            type="submit"
            className="bg-cyber-cyan hover:bg-cyan-400 text-slate-950 px-6 py-2.5 rounded-lg text-xs font-bold transition-all shadow-cyber-glow-cyan flex items-center gap-2"
          >
            <Save className="h-4 w-4" /> Save System Settings
          </button>
        </form>
      </div>
    </DashboardLayout>
  );
};

export default Settings;
