import React from 'react';
import { Sliders, ToggleLeft } from 'lucide-react';
import DashboardLayout from '../components/DashboardLayout';

const Settings: React.FC = () => {
  return (
    <DashboardLayout>
      <div className="flex flex-col gap-8 max-w-2xl">
        <div>
          <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white">System Settings</h1>
          <p className="text-slate-400 text-xs mt-1">Configure your personal dashboard display, API sync parameters, and threshold triggers.</p>
        </div>

        {/* Audit threshold settings card */}
        <div className="glass-panel p-6 rounded-xl border border-cyber-border">
          <h3 className="font-display font-bold text-md text-white mb-4 flex items-center gap-2">
            <Sliders className="h-4 w-4 text-cyber-cyan" /> Scan Preferences
          </h3>
          <div className="space-y-4">
            <div className="flex justify-between items-center border-b border-cyber-border pb-4">
              <div>
                <p className="text-xs font-semibold text-white">Safe Threshold</p>
                <p className="text-[10px] text-slate-400">Score below which a smart contract is rated clean.</p>
              </div>
              <span className="font-mono text-xs font-bold bg-cyber-card-light border border-cyber-border px-2.5 py-1 rounded text-white">40</span>
            </div>
            <div className="flex justify-between items-center">
              <div>
                <p className="text-xs font-semibold text-white">Danger Threshold</p>
                <p className="text-[10px] text-slate-400">Score above which warnings are flagged.</p>
              </div>
              <span className="font-mono text-xs font-bold bg-cyber-card-light border border-cyber-border px-2.5 py-1 rounded text-white">75</span>
            </div>
          </div>
        </div>

        {/* Display settings card */}
        <div className="glass-panel p-6 rounded-xl border border-cyber-border">
          <h3 className="font-display font-bold text-md text-white mb-4 flex items-center gap-2">
            <ToggleLeft className="h-4 w-4 text-cyber-purple" /> Preferences
          </h3>
          <div className="flex justify-between items-center">
            <div>
              <p className="text-xs font-semibold text-white">Theme Mode</p>
              <p className="text-[10px] text-slate-400">Currently using Dark Cyber (forced default).</p>
            </div>
            <span className="text-[10px] font-bold uppercase tracking-wider text-cyber-purple bg-cyber-purple/10 px-2 py-1 rounded border border-cyber-purple/20">
              Dark Mode Active
            </span>
          </div>
        </div>
      </div>
    </DashboardLayout>
  );
};

export default Settings;
