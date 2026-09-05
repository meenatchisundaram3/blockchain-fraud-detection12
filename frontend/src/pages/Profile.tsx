import React, { useState } from 'react';
import { Key, CheckCircle, AlertCircle, Loader2, ShieldCheck, Activity, FileText, Cpu, Clock, UserCheck } from 'lucide-react';
import { useQuery } from '@tanstack/react-query';
import { useAuth } from '../context/AuthContext';
import { api } from '../services/api';
import DashboardLayout from '../components/DashboardLayout';

const Profile: React.FC = () => {
  const { user } = useAuth();
  const [oldPassword, setOldPassword] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [success, setSuccess] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // Fetch live stats
  const { data: stats } = useQuery({
    queryKey: ['dashboard-stats-profile'],
    queryFn: async () => {
      const res = await api.get('/dashboard/stats');
      return res.data;
    },
  });

  const handlePasswordChange = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setSuccess(false);
    setIsLoading(true);

    try {
      await api.post('/auth/change-password', {
        old_password: oldPassword,
        new_password: newPassword,
      });
      setSuccess(true);
      setOldPassword('');
      setNewPassword('');
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to change password. Please check your credentials.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <DashboardLayout>
      <div className="flex flex-col gap-8 max-w-4xl">
        <div>
          <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white">Auditor Profile & Security</h1>
          <p className="text-slate-400 text-xs mt-1">Manage your operator credentials, access permissions, and view audit productivity.</p>
        </div>

        {/* User Identity & Stats Header */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="md:col-span-2 glass-panel p-6 rounded-xl border border-cyber-border flex items-center gap-5">
            <div className="h-16 w-16 rounded-2xl bg-gradient-to-br from-cyber-cyan/20 to-cyber-purple/30 flex items-center justify-center border border-cyber-cyan/40 text-2xl font-bold text-cyber-cyan shadow-cyber-glow-cyan">
              {user?.full_name?.charAt(0).toUpperCase() || 'A'}
            </div>
            <div className="flex-1">
              <div className="flex items-center gap-2">
                <h3 className="font-display font-bold text-lg text-white">{user?.full_name || 'Aegis Security Auditor'}</h3>
                <span className="bg-cyber-green/10 text-cyber-green text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded border border-cyber-green/30 flex items-center gap-1">
                  <UserCheck className="h-3 w-3" /> Active
                </span>
              </div>
              <p className="text-xs text-slate-300 mt-1 font-mono">{user?.email}</p>
              <div className="mt-3 flex flex-wrap gap-2">
                <span className="bg-cyber-cyan/10 text-cyber-cyan text-[10px] font-bold uppercase tracking-wider px-2.5 py-0.5 rounded border border-cyber-cyan/30 flex items-center gap-1">
                  <ShieldCheck className="h-3 w-3" /> Role: {user?.role}
                </span>
                <span className="bg-slate-800 text-slate-300 text-[10px] font-mono px-2.5 py-0.5 rounded border border-slate-700 flex items-center gap-1">
                  <Clock className="h-3 w-3 text-slate-400" /> Token Refresh: 7-Day Rotated
                </span>
              </div>
            </div>
          </div>

          <div className="glass-panel p-5 rounded-xl border border-cyber-border flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className="text-xs font-semibold uppercase text-slate-400">Total Audits</span>
              <Activity className="h-4 w-4 text-cyber-cyan" />
            </div>
            <div className="my-2">
              <div className="text-2xl font-mono font-bold text-white">
                {(stats?.tokens_count || 0) + (stats?.wallets_count || 0)}
              </div>
              <p className="text-[10px] text-slate-400 mt-0.5">Scanned on-chain contracts & wallets</p>
            </div>
            <div className="flex justify-between text-[11px] font-mono pt-2 border-t border-cyber-border text-slate-400">
              <span>Tokens: {stats?.tokens_count || 0}</span>
              <span>Wallets: {stats?.wallets_count || 0}</span>
            </div>
          </div>
        </div>

        {/* Operational Statistics Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="glass-panel p-5 rounded-xl border border-cyber-border">
            <div className="flex items-center justify-between text-slate-400 text-xs font-semibold mb-2">
              <span>Reports Created</span>
              <FileText className="h-4 w-4 text-cyber-purple" />
            </div>
            <div className="text-xl font-mono font-bold text-cyber-purple">
              {stats?.reports_count || 0} PDF Dossiers
            </div>
            <p className="text-[10px] text-slate-400 mt-1">Exportable forensic intelligence reports</p>
          </div>

          <div className="glass-panel p-5 rounded-xl border border-cyber-border">
            <div className="flex items-center justify-between text-slate-400 text-xs font-semibold mb-2">
              <span>Threats Intercepted</span>
              <Cpu className="h-4 w-4 text-cyber-red" />
            </div>
            <div className="text-xl font-mono font-bold text-cyber-red">
              {stats?.threats_count || 0} Malicious Contracts
            </div>
            <p className="text-[10px] text-slate-400 mt-1">Flagged honeypots & high-risk drainers</p>
          </div>

          <div className="glass-panel p-5 rounded-xl border border-cyber-border">
            <div className="flex items-center justify-between text-slate-400 text-xs font-semibold mb-2">
              <span>Mean Risk Index</span>
              <ShieldCheck className="h-4 w-4 text-cyber-green" />
            </div>
            <div className="text-xl font-mono font-bold text-cyber-green">
              {stats?.avg_risk_score ? `${stats.avg_risk_score} / 100` : '0 / 100'}
            </div>
            <p className="text-[10px] text-slate-400 mt-1">Platform-wide average vulnerability score</p>
          </div>
        </div>

        {/* Password Reset Card */}
        <div className="glass-panel p-6 rounded-xl border border-cyber-border">
          <h3 className="font-display font-bold text-md text-white mb-4 flex items-center gap-2">
            <Key className="h-4 w-4 text-cyber-purple" /> Update Security Credentials
          </h3>

          {error && (
            <div className="mb-4 bg-cyber-red/10 border border-cyber-red/40 rounded-lg p-3 text-xs text-cyber-red flex items-center gap-2">
              <AlertCircle className="h-4 w-4 shrink-0" />
              {error}
            </div>
          )}

          {success && (
            <div className="mb-4 bg-cyber-green/10 border border-cyber-green/40 rounded-lg p-3 text-xs text-cyber-green flex items-center gap-2">
              <CheckCircle className="h-4 w-4 shrink-0" />
              Password updated successfully!
            </div>
          )}

          <form onSubmit={handlePasswordChange} className="space-y-4 max-w-xl">
            <div>
              <label className="block text-xs font-semibold uppercase tracking-wider text-slate-400 mb-1.5">
                Current Password
              </label>
              <input
                type="password"
                required
                value={oldPassword}
                onChange={(e) => setOldPassword(e.target.value)}
                placeholder="••••••••"
                className="w-full bg-cyber-bg border border-cyber-border rounded-lg px-4 py-2.5 text-xs text-white focus:outline-none focus:border-cyber-purple transition-colors"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold uppercase tracking-wider text-slate-400 mb-1.5">
                New Password
              </label>
              <input
                type="password"
                required
                value={newPassword}
                onChange={(e) => setNewPassword(e.target.value)}
                placeholder="Minimum 6 characters"
                minLength={6}
                className="w-full bg-cyber-bg border border-cyber-border rounded-lg px-4 py-2.5 text-xs text-white focus:outline-none focus:border-cyber-purple transition-colors"
              />
            </div>

            <button
              type="submit"
              disabled={isLoading}
              className="bg-cyber-purple hover:bg-purple-500 text-white px-5 py-2.5 rounded-lg text-xs font-bold transition-all shadow-cyber-glow-purple flex items-center gap-2 disabled:opacity-50"
            >
              {isLoading ? <Loader2 className="h-3 w-3 animate-spin" /> : 'Save New Password'}
            </button>
          </form>
        </div>
      </div>
    </DashboardLayout>
  );
};

export default Profile;
