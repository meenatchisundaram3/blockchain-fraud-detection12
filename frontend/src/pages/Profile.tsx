import React, { useState } from 'react';
import { Key, CheckCircle, AlertCircle, Loader2 } from 'lucide-react';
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
      <div className="flex flex-col gap-8 max-w-2xl">
        <div>
          <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white">My Profile</h1>
          <p className="text-slate-400 text-xs mt-1">Manage your account profile parameters and security credentials.</p>
        </div>

        {/* User Card */}
        <div className="glass-panel p-6 rounded-xl border border-cyber-border flex items-center gap-4">
          <div className="h-14 w-14 rounded-full bg-cyber-card-light flex items-center justify-center border border-cyber-border text-lg font-bold text-cyber-cyan">
            {user?.full_name?.charAt(0).toUpperCase() || 'U'}
          </div>
          <div>
            <h3 className="font-display font-bold text-lg text-white">{user?.full_name || 'Aegis Auditor'}</h3>
            <p className="text-sm text-slate-300 mt-0.5">{user?.email}</p>
            <span className="mt-2 inline-block bg-cyber-cyan/10 text-cyber-cyan text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded border border-cyber-cyan/20">
              Role: {user?.role}
            </span>
          </div>
        </div>

        {/* Password Reset Card */}
        <div className="glass-panel p-6 rounded-xl border border-cyber-border">
          <h3 className="font-display font-bold text-md text-white mb-4 flex items-center gap-2">
            <Key className="h-4 w-4 text-cyber-purple" /> Update Credentials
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

          <form onSubmit={handlePasswordChange} className="space-y-4">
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
                className="w-full bg-cyber-bg border border-cyber-border rounded-lg px-4 py-2 text-xs text-white focus:outline-none focus:border-cyber-purple transition-colors"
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
                className="w-full bg-cyber-bg border border-cyber-border rounded-lg px-4 py-2 text-xs text-white focus:outline-none focus:border-cyber-purple transition-colors"
              />
            </div>

            <button
              type="submit"
              disabled={isLoading}
              className="bg-cyber-purple hover:bg-purple-500 text-white px-4 py-2 rounded-lg text-xs font-bold transition-all shadow-cyber-glow-purple flex items-center gap-2 disabled:opacity-50"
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
