import React, { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { 
  Users, Sliders, Cpu, FileText, CheckCircle, ToggleLeft, ToggleRight, Loader2, Save,
  Download, Search, Filter, ChevronLeft, ChevronRight 
} from 'lucide-react';

import DashboardLayout from '../components/DashboardLayout';
import { api } from '../services/api';

interface UserItem {
  id: string;
  email: string;
  full_name: string;
  role: string;
  is_active: boolean;
  created_at: string;
}

interface AuditLogItem {
  id: string;
  email: string;
  action: string;
  details: string;
  ip_address: string | null;
  created_at: string;
}

interface SettingItem {
  key: string;
  value: string;
  description: string;
}

interface MLModelItem {
  name: string;
  version: string;
  metrics: {
    accuracy: number;
    f1_score: number;
    auc: number;
  };
  status: string;
  description: string;
}

const Admin: React.FC = () => {
  const queryClient = useQueryClient();
  const [activeTab, setActiveTab] = useState<'users' | 'settings' | 'models' | 'logs'>('users');
  const [successMsg, setSuccessMsg] = useState<string | null>(null);

  // Audit log filtering & pagination states
  const [logSearch, setLogSearch] = useState('');
  const [logActionFilter, setLogActionFilter] = useState('all');
  const [logPage, setLogPage] = useState(1);
  const logLimit = 15;

  // Queries
  const { data: users, isLoading: usersLoading } = useQuery<UserItem[]>({
    queryKey: ['admin-users'],
    queryFn: async () => {
      const response = await api.get<UserItem[]>('/admin/users');
      return response.data;
    },
    enabled: activeTab === 'users',
  });

  const { data: settings, isLoading: settingsLoading } = useQuery<SettingItem[]>({
    queryKey: ['admin-settings'],
    queryFn: async () => {
      const response = await api.get<SettingItem[]>('/admin/settings');
      return response.data;
    },
    enabled: activeTab === 'settings',
  });

  const { data: models, isLoading: modelsLoading } = useQuery<MLModelItem[]>({
    queryKey: ['admin-models'],
    queryFn: async () => {
      const response = await api.get<MLModelItem[]>('/admin/ml-models');
      return response.data;
    },
    enabled: activeTab === 'models',
  });

  const { data: logs, isLoading: logsLoading } = useQuery<AuditLogItem[]>({
    queryKey: ['admin-logs', logActionFilter, logSearch, logPage],
    queryFn: async () => {
      const params = new URLSearchParams();
      if (logActionFilter !== 'all') params.append('action', logActionFilter);
      if (logSearch.trim()) params.append('search', logSearch.trim());
      params.append('page', String(logPage));
      params.append('limit', String(logLimit));

      const response = await api.get<AuditLogItem[]>(`/admin/logs?${params.toString()}`);
      return response.data;
    },
    enabled: activeTab === 'logs',
  });

  // Export audit logs as JSON file
  const handleExportLogs = () => {
    if (!logs || logs.length === 0) return;
    const dataStr = 'data:text/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(logs, null, 2));
    const downloadAnchor = document.createElement('a');
    downloadAnchor.setAttribute('href', dataStr);
    downloadAnchor.setAttribute('download', `audit_trail_logs_${new Date().toISOString().slice(0, 10)}.json`);
    document.body.appendChild(downloadAnchor);
    downloadAnchor.click();
    downloadAnchor.remove();
  };

  // Helper for action badge coloring
  const getActionBadgeClass = (action: string) => {
    switch (action.toLowerCase()) {
      case 'user_login':
      case 'user_login_json':
        return 'bg-cyber-cyan/10 text-cyber-cyan border-cyber-cyan/30';
      case 'token_audit':
        return 'bg-cyber-purple/10 text-cyber-purple border-cyber-purple/30';
      case 'wallet_audit':
        return 'bg-blue-500/10 text-blue-400 border-blue-500/30';
      case 'user_register':
        return 'bg-cyber-green/10 text-cyber-green border-cyber-green/30';
      case 'toggle_user_active':
        return 'bg-amber-500/10 text-amber-400 border-amber-500/30';
      case 'update_setting':
        return 'bg-yellow-500/10 text-yellow-400 border-yellow-500/30';
      default:
        return 'bg-slate-800 text-slate-300 border-slate-700';
    }
  };

  // Mutations
  const toggleUserMutation = useMutation<void, any, string>({
    mutationFn: async (userId: string) => {
      await api.put(`/admin/users/${userId}/toggle-active`);
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['admin-users'] });
      setSuccessMsg('User account status updated.');
      setTimeout(() => setSuccessMsg(null), 3000);
    },
  });

  const updateSettingMutation = useMutation<void, any, { key: string; value: string }>({
    mutationFn: async ({ key, value }) => {
      await api.put(`/admin/settings/${key}`, { value });
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['admin-settings'] });
      setSuccessMsg('System setting updated successfully.');
      setTimeout(() => setSuccessMsg(null), 3000);
    },
  });

  return (
    <DashboardLayout>
      <div className="flex flex-col gap-8 max-w-5xl mx-auto w-full">
        <div>
          <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white">Administrator Panel</h1>
          <p className="text-slate-400 text-xs mt-1">Configure platform settings, control machine learning predictions, manage user access, and audit log files.</p>
        </div>

        {/* Success Alert */}
        {successMsg && (
          <div className="bg-cyber-green/10 border border-cyber-green/40 rounded-lg p-3 text-xs text-cyber-green flex items-center gap-2">
            <CheckCircle className="h-4 w-4 shrink-0" />
            {successMsg}
          </div>
        )}

        {/* Tabs Bar */}
        <div className="flex border-b border-cyber-border overflow-x-auto gap-4">
          <button
            onClick={() => setActiveTab('users')}
            className={`pb-3 text-xs font-bold uppercase tracking-wider transition-colors flex items-center gap-2 border-b-2 px-1 ${
              activeTab === 'users' ? 'border-cyber-cyan text-cyber-cyan' : 'border-transparent text-slate-400 hover:text-white'
            }`}
          >
            <Users className="h-4 w-4" /> Users Directory
          </button>
          <button
            onClick={() => setActiveTab('settings')}
            className={`pb-3 text-xs font-bold uppercase tracking-wider transition-colors flex items-center gap-2 border-b-2 px-1 ${
              activeTab === 'settings' ? 'border-cyber-purple text-cyber-purple' : 'border-transparent text-slate-400 hover:text-white'
            }`}
          >
            <Sliders className="h-4 w-4" /> Security Settings
          </button>
          <button
            onClick={() => setActiveTab('models')}
            className={`pb-3 text-xs font-bold uppercase tracking-wider transition-colors flex items-center gap-2 border-b-2 px-1 ${
              activeTab === 'models' ? 'border-cyber-cyan text-cyber-cyan' : 'border-transparent text-slate-400 hover:text-white'
            }`}
          >
            <Cpu className="h-4 w-4" /> ML Classifier Models
          </button>
          <button
            onClick={() => setActiveTab('logs')}
            className={`pb-3 text-xs font-bold uppercase tracking-wider transition-colors flex items-center gap-2 border-b-2 px-1 ${
              activeTab === 'logs' ? 'border-cyber-purple text-cyber-purple' : 'border-transparent text-slate-400 hover:text-white'
            }`}
          >
            <FileText className="h-4 w-4" /> System Audit Logs
          </button>
        </div>

        {/* Tab Contents */}
        <div className="glass-panel p-6 rounded-xl border border-cyber-border min-h-[300px] flex flex-col justify-between">
          
          {/* Tab 1: Users */}
          {activeTab === 'users' && (
            <div>
              <h3 className="font-display font-bold text-lg text-white mb-4">Registered Accounts</h3>
              {usersLoading ? (
                <div className="py-12 flex justify-center"><Loader2 className="h-6 w-6 animate-spin text-cyber-cyan" /></div>
              ) : (
                <div className="overflow-x-auto">
                  <table className="w-full text-left border-collapse text-xs">
                    <thead>
                      <tr className="border-b border-cyber-border/60 font-bold text-cyber-text-muted pb-2">
                        <th className="pb-3">Full Name</th>
                        <th className="pb-3">Email Address</th>
                        <th className="pb-3">Role</th>
                        <th className="pb-3">Status</th>
                        <th className="pb-3 text-right">Actions</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-cyber-border/40">
                      {users?.map((u) => (
                        <tr key={u.id} className="hover:bg-cyber-card-light/10 transition-colors">
                          <td className="py-3.5 font-bold text-slate-200">{u.full_name}</td>
                          <td className="py-3.5 text-slate-300 select-all font-mono">{u.email}</td>
                          <td className="py-3.5 uppercase text-cyber-cyan font-bold tracking-wider">{u.role}</td>
                          <td className="py-3.5">
                            <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                              u.is_active ? 'bg-cyber-green/10 text-cyber-green' : 'bg-cyber-red/10 text-cyber-red'
                            }`}>
                              {u.is_active ? 'Active' : 'Deactivated'}
                            </span>
                          </td>
                          <td className="py-3.5 text-right">
                            <button
                              onClick={() => toggleUserMutation.mutate(u.id)}
                              disabled={toggleUserMutation.isPending}
                              className={`p-1 rounded transition-colors ${
                                u.is_active ? 'text-cyber-red hover:bg-cyber-red/10' : 'text-cyber-green hover:bg-cyber-green/10'
                              }`}
                              title={u.is_active ? 'Deactivate User' : 'Activate User'}
                            >
                              {u.is_active ? <ToggleRight className="h-5 w-5" /> : <ToggleLeft className="h-5 w-5" />}
                            </button>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </div>
          )}

          {/* Tab 2: Settings */}
          {activeTab === 'settings' && (
            <div>
              <h3 className="font-display font-bold text-lg text-white mb-4">Security Integrations & Thresholds</h3>
              {settingsLoading ? (
                <div className="py-12 flex justify-center"><Loader2 className="h-6 w-6 animate-spin text-cyber-purple" /></div>
              ) : (
                <div className="space-y-6">
                  {settings?.map((item) => (
                    <div key={item.key} className="p-4 bg-cyber-bg/40 border border-cyber-border rounded-lg flex flex-col md:flex-row justify-between items-start md:items-center gap-4 text-xs">
                      <div className="flex-1">
                        <p className="font-bold text-white font-mono">{item.key}</p>
                        <p className="text-slate-400 mt-1 text-[11px] leading-relaxed">{item.description}</p>
                      </div>
                      <div className="flex items-center gap-3 shrink-0">
                        {item.value === 'true' || item.value === 'false' ? (
                          <button
                            onClick={() => updateSettingMutation.mutate({ key: item.key, value: item.value === 'true' ? 'false' : 'true' })}
                            disabled={updateSettingMutation.isPending}
                            className={`p-1 rounded transition-colors ${
                              item.value === 'true' ? 'text-cyber-cyan' : 'text-slate-500'
                            }`}
                          >
                            {item.value === 'true' ? <ToggleRight className="h-6 w-6" /> : <ToggleLeft className="h-6 w-6" />}
                          </button>
                        ) : (
                          <form 
                            onSubmit={(e) => {
                              e.preventDefault();
                              const target = e.target as HTMLFormElement;
                              const input = target.elements.namedItem('setting-val') as HTMLInputElement;
                              updateSettingMutation.mutate({ key: item.key, value: input.value });
                            }}
                            className="flex gap-2"
                          >
                            <input
                              type="text"
                              name="setting-val"
                              defaultValue={item.value}
                              className="bg-cyber-bg border border-cyber-border rounded px-2.5 py-1 text-xs text-white focus:outline-none w-20 text-center font-mono"
                            />
                            <button
                              type="submit"
                              disabled={updateSettingMutation.isPending}
                              className="p-1 rounded bg-cyber-purple hover:bg-purple-500 text-white transition-colors"
                            >
                              <Save className="h-4 w-4" />
                            </button>
                          </form>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}

          {/* Tab 3: Model Versioning */}
          {activeTab === 'models' && (
            <div>
              <h3 className="font-display font-bold text-lg text-white mb-4">Machine Learning Classifiers</h3>
              {modelsLoading ? (
                <div className="py-12 flex justify-center"><Loader2 className="h-6 w-6 animate-spin text-cyber-cyan" /></div>
              ) : (
                <div className="grid md:grid-cols-3 gap-6">
                  {models?.map((m) => (
                    <div key={m.name} className="p-4 bg-cyber-card-light/40 rounded-lg border border-cyber-border flex flex-col justify-between">
                      <div>
                        <div className="flex justify-between items-start mb-3">
                          <h4 className="font-display font-bold text-sm text-white leading-tight">{m.name}</h4>
                          <span className={`text-[9px] font-bold px-1.5 py-0.5 rounded ${
                            m.status === 'Active' ? 'bg-cyber-cyan/10 text-cyber-cyan' : 'bg-slate-800 text-slate-400'
                          }`}>
                            {m.version}
                          </span>
                        </div>
                        <p className="text-[10px] text-slate-400 leading-relaxed mb-4">{m.description}</p>
                      </div>

                      <div className="border-t border-cyber-border/40 pt-3 text-[10px] font-mono">
                        <p className="text-slate-400 font-bold uppercase tracking-wider mb-2 text-[9px]">Validation Metrics</p>
                        <div className="space-y-1 text-slate-300">
                          <div className="flex justify-between">
                            <span>Accuracy:</span>
                            <span className="font-bold text-white">{m.metrics.accuracy * 100}%</span>
                          </div>
                          <div className="flex justify-between">
                            <span>F1-Score:</span>
                            <span className="font-bold text-white">{m.metrics.f1_score}</span>
                          </div>
                          <div className="flex justify-between">
                            <span>ROC-AUC:</span>
                            <span className="font-bold text-white">{m.metrics.auc}</span>
                          </div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}

          {/* Tab 4: Logs */}
          {activeTab === 'logs' && (
            <div>
              <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-4">
                <div>
                  <h3 className="font-display font-bold text-lg text-white">Audit Trail Logs</h3>
                  <p className="text-slate-400 text-xs mt-0.5">Filterable event timeline of system authorizations and blockchain scans.</p>
                </div>
                <button
                  onClick={handleExportLogs}
                  disabled={!logs || logs.length === 0}
                  className="bg-slate-800 hover:bg-slate-700 text-white text-xs font-bold px-3 py-1.5 rounded-lg border border-cyber-border flex items-center gap-2 transition-all disabled:opacity-50"
                >
                  <Download className="h-3.5 w-3.5 text-cyber-cyan" /> Export JSON
                </button>
              </div>

              {/* Filters Bar */}
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 mb-4">
                <div className="sm:col-span-2 relative">
                  <Search className="absolute left-3 top-2.5 h-3.5 w-3.5 text-slate-400" />
                  <input
                    type="text"
                    value={logSearch}
                    onChange={(e) => { setLogSearch(e.target.value); setLogPage(1); }}
                    placeholder="Search logs by keyword, details, or IP address..."
                    className="w-full bg-cyber-bg border border-cyber-border rounded-lg pl-9 pr-4 py-2 text-xs text-white focus:outline-none focus:border-cyber-cyan transition-colors"
                  />
                </div>
                <div className="relative">
                  <Filter className="absolute left-3 top-2.5 h-3.5 w-3.5 text-slate-400" />
                  <select
                    value={logActionFilter}
                    onChange={(e) => { setLogActionFilter(e.target.value); setLogPage(1); }}
                    className="w-full bg-cyber-bg border border-cyber-border rounded-lg pl-9 pr-4 py-2 text-xs text-white focus:outline-none focus:border-cyber-cyan transition-colors appearance-none cursor-pointer"
                  >
                    <option value="all">All Action Events</option>
                    <option value="user_login">User Login (OAuth2)</option>
                    <option value="user_login_json">User Login (JSON)</option>
                    <option value="user_register">User Registered</option>
                    <option value="token_audit">Token Audits</option>
                    <option value="wallet_audit">Wallet Audits</option>
                    <option value="toggle_user_active">Account Toggled</option>
                    <option value="update_setting">Settings Modified</option>
                  </select>
                </div>
              </div>

              {logsLoading ? (
                <div className="py-12 flex justify-center"><Loader2 className="h-6 w-6 animate-spin text-cyber-purple" /></div>
              ) : (
                <>
                  <div className="overflow-x-auto">
                    <table className="w-full text-left border-collapse text-[11px] font-mono">
                      <thead>
                        <tr className="border-b border-cyber-border text-xs text-cyber-text-muted pb-2">
                          <th className="pb-3">Timestamp</th>
                          <th className="pb-3">User</th>
                          <th className="pb-3">Action Type</th>
                          <th className="pb-3">Event Details</th>
                          <th className="pb-3 text-right">IP Address</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-cyber-border/40">
                        {logs && logs.length > 0 ? (
                          logs.map((l) => (
                            <tr key={l.id} className="hover:bg-cyber-card-light/10 text-slate-300 transition-colors">
                              <td className="py-3 font-semibold text-slate-400 whitespace-nowrap">
                                {new Date(l.created_at).toLocaleDateString()} {new Date(l.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                              </td>
                              <td className="py-3 text-slate-200 font-sans">{l.email}</td>
                              <td className="py-3">
                                <span className={`text-[10px] font-bold px-2 py-0.5 rounded border uppercase tracking-wider ${getActionBadgeClass(l.action)}`}>
                                  {l.action}
                                </span>
                              </td>
                              <td className="py-3 text-slate-300 max-w-sm truncate" title={l.details}>
                                {l.details}
                              </td>
                              <td className="py-3 text-right text-slate-400 whitespace-nowrap">{l.ip_address || '127.0.0.1'}</td>
                            </tr>
                          ))
                        ) : (
                          <tr>
                            <td colSpan={5} className="py-8 text-center text-slate-500 font-sans text-xs">
                              No audit records match the query criteria.
                            </td>
                          </tr>
                        )}
                      </tbody>
                    </table>
                  </div>

                  {/* Pagination Controls */}
                  <div className="flex justify-between items-center mt-4 pt-3 border-t border-cyber-border text-xs text-slate-400">
                    <span>Showing Page {logPage} (Max {logLimit} logs / page)</span>
                    <div className="flex gap-2">
                      <button
                        onClick={() => setLogPage((p) => Math.max(1, p - 1))}
                        disabled={logPage === 1}
                        className="p-1.5 rounded bg-slate-800 hover:bg-slate-700 text-white disabled:opacity-40 transition-colors"
                      >
                        <ChevronLeft className="h-4 w-4" />
                      </button>
                      <button
                        onClick={() => setLogPage((p) => p + 1)}
                        disabled={!logs || logs.length < logLimit}
                        className="p-1.5 rounded bg-slate-800 hover:bg-slate-700 text-white disabled:opacity-40 transition-colors"
                      >
                        <ChevronRight className="h-4 w-4" />
                      </button>
                    </div>
                  </div>
                </>
              )}
            </div>
          )}

        </div>
      </div>
    </DashboardLayout>
  );
};

export default Admin;
