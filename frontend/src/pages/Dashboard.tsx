import React from 'react';
import { useQuery } from '@tanstack/react-query';
import { Cpu, Wallet, ShieldAlert, FileSpreadsheet, PlusCircle, ArrowUpRight, Loader2 } from 'lucide-react';
import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

import DashboardLayout from '../components/DashboardLayout';
import { api } from '../services/api';

interface DashboardStats {
  tokens_count: number;
  wallets_count: number;
  threats_count: number;
  reports_count: number;
  avg_risk_score: number;
}

interface RiskDistribution {
  category: string;
  tokens: number;
  wallets: number;
  total: number;
}

interface RecentActivity {
  id: string;
  address: string;
  name: string;
  type: string;
  score: number;
  created_at: string;
}

const Dashboard: React.FC = () => {
  // 1. Fetch dashboard stats
  const { data: stats, isLoading: statsLoading } = useQuery<DashboardStats>({
    queryKey: ['dashboard-stats'],
    queryFn: async () => {
      const response = await api.get<DashboardStats>('/dashboard/stats');
      return response.data;
    },
  });

  // 2. Fetch risk distribution
  const { data: riskDist, isLoading: distLoading } = useQuery<RiskDistribution[]>({
    queryKey: ['dashboard-risk-distribution'],
    queryFn: async () => {
      const response = await api.get<RiskDistribution[]>('/dashboard/risk-distribution');
      return response.data;
    },
  });

  // 3. Fetch recent activities
  const { data: activities, isLoading: activityLoading } = useQuery<RecentActivity[]>({
    queryKey: ['dashboard-recent-activity'],
    queryFn: async () => {
      const response = await api.get<RecentActivity[]>('/dashboard/recent-activity');
      return response.data;
    },
  });

  const statsCards = [
    { 
      name: 'Tokens Analyzed', 
      value: statsLoading ? '...' : stats?.tokens_count.toString() || '0', 
      icon: Cpu, 
      desc: 'Smart contract records', 
      color: 'text-cyber-cyan' 
    },
    { 
      name: 'Wallets Audited', 
      value: statsLoading ? '...' : stats?.wallets_count.toString() || '0', 
      icon: Wallet, 
      desc: 'Unique addresses checked', 
      color: 'text-cyber-purple' 
    },
    { 
      name: 'Threats Detected', 
      value: statsLoading ? '...' : stats?.threats_count.toString() || '0', 
      icon: ShieldAlert, 
      desc: 'Risk index > threshold', 
      color: 'text-cyber-red' 
    },
    { 
      name: 'Reports Exported', 
      value: statsLoading ? '...' : stats?.reports_count.toString() || '0', 
      icon: FileSpreadsheet, 
      desc: 'PDF/CSV downloads ready', 
      color: 'text-cyber-green' 
    },
  ];

  return (
    <DashboardLayout>
      <div className="flex flex-col gap-8">
        
        {/* Welcome Section */}
        <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
          <div>
            <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white">Security Overview</h1>
            <p className="text-slate-400 text-xs mt-1">Audit active smart contracts and wallet metrics to determine risk indices.</p>
          </div>
          <div className="flex gap-3">
            <Link to="/token-analyzer" className="bg-cyber-cyan hover:bg-cyan-500 text-black px-4 py-2 rounded-lg font-bold text-xs flex items-center gap-2 transition-colors shadow-cyber-glow-cyan">
              <PlusCircle className="h-4 w-4" /> Scan Token
            </Link>
            <Link to="/wallet-analyzer" className="glass-panel hover:bg-cyber-card-light text-white px-4 py-2 rounded-lg font-bold text-xs border border-cyber-border flex items-center gap-2 transition-colors">
              <PlusCircle className="h-4 w-4 text-cyber-purple" /> Scan Wallet
            </Link>
          </div>
        </div>

        {/* Stats Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          {statsCards.map((stat, i) => {
            const Icon = stat.icon;
            return (
              <motion.div
                key={stat.name}
                initial={{ opacity: 0, y: 15 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.3, delay: i * 0.05 }}
                className="glass-panel p-6 rounded-xl border border-cyber-border"
              >
                <div className="flex justify-between items-start">
                  <div>
                    <p className="text-xs text-cyber-text-muted font-bold uppercase tracking-wider">{stat.name}</p>
                    {statsLoading ? (
                      <div className="h-9 w-16 bg-cyber-card-light rounded animate-pulse mt-2" />
                    ) : (
                      <p className="text-3xl font-display font-extrabold text-white mt-2">{stat.value}</p>
                    )}
                  </div>
                  <div className={`p-2.5 rounded-lg bg-cyber-card-light ${stat.color} border border-cyber-border`}>
                    <Icon className="h-5 w-5" />
                  </div>
                </div>
                <div className="mt-4 text-[10px] text-slate-400">
                  <span>{stat.desc}</span>
                </div>
              </motion.div>
            );
          })}
        </div>

        {/* Charts & Activity Feeds */}
        <div className="grid lg:grid-cols-3 gap-8">
          
          {/* Recent Scans list */}
          <div className="lg:col-span-2 glass-panel p-6 rounded-xl border border-cyber-border flex flex-col justify-between">
            <div>
              <div className="flex justify-between items-center mb-6">
                <h3 className="font-display font-bold text-lg text-white">Latest Security Analyses</h3>
                <Link to="/reports" className="text-xs text-cyber-cyan hover:underline flex items-center gap-1">
                  View all reports <ArrowUpRight className="h-3 w-3" />
                </Link>
              </div>
              
              {activityLoading ? (
                <div className="flex flex-col justify-center items-center py-12 gap-2">
                  <Loader2 className="h-6 w-6 text-cyber-cyan animate-spin" />
                  <span className="text-xs text-slate-400 font-mono">Querying transaction log databases...</span>
                </div>
              ) : !activities || activities.length === 0 ? (
                <div className="text-center py-12">
                  <p className="text-sm text-slate-400">No recent audits found.</p>
                  <p className="text-xs text-cyber-text-muted mt-1">Submit your first audit request to view threat listings.</p>
                </div>
              ) : (
                <div className="overflow-x-auto">
                  <table className="w-full text-left border-collapse">
                    <thead>
                      <tr className="border-b border-cyber-border text-xs text-cyber-text-muted uppercase font-bold">
                        <th className="pb-3">Subject / Address</th>
                        <th className="pb-3">Type</th>
                        <th className="pb-3">Risk score</th>
                        <th className="pb-3 text-right font-display">Status</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-cyber-border/40 text-xs">
                      {activities.map((item) => (
                        <tr key={item.id} className="hover:bg-cyber-card-light/20 transition-colors">
                          <td className="py-4 font-semibold text-white">
                            <div className="font-bold text-slate-100">{item.name}</div>
                            <div className="text-[10px] text-cyber-text-muted mt-0.5 font-mono select-all">{item.address}</div>
                          </td>
                          <td className="py-4 text-slate-300">{item.type}</td>
                          <td className="py-4">
                            <div className="flex items-center gap-2">
                              <div className="w-12 bg-cyber-bg h-1.5 rounded-full overflow-hidden">
                                <div 
                                  className={`h-full rounded-full ${
                                    item.score > 70 ? 'bg-cyber-red' : item.score > 40 ? 'bg-cyber-yellow' : 'bg-cyber-green'
                                  }`} 
                                  style={{ width: `${item.score}%` }} 
                                />
                              </div>
                              <span className="font-bold text-slate-200">{item.score}/100</span>
                            </div>
                          </td>
                          <td className="py-4 text-right">
                            <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                              item.score < 40 ? 'bg-cyber-green/10 text-cyber-green border border-cyber-green/20' :
                              item.score < 75 ? 'bg-cyber-yellow/10 text-cyber-yellow border border-cyber-yellow/20' :
                              'bg-cyber-red/10 text-cyber-red border border-cyber-red/20'
                            }`}>
                              {item.score < 40 ? 'Safe' : item.score < 75 ? 'Suspicious' : 'Danger'}
                            </span>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </div>
            
            {!activityLoading && activities && activities.length > 0 && (
              <div className="border-t border-cyber-border pt-4 mt-4 text-[10px] text-cyber-text-muted text-right">
                Showing top 5 latest scans.
              </div>
            )}
          </div>

          {/* Risk Distribution Chart */}
          <div className="glass-panel p-6 rounded-xl border border-cyber-border flex flex-col justify-between">
            <div>
              <h3 className="font-display font-bold text-lg text-white mb-2">Threat Categorization</h3>
              <p className="text-slate-400 text-xs leading-relaxed mb-6">Distribution count of scanned smart contracts and wallet profiles.</p>

              {distLoading ? (
                <div className="h-48 flex justify-center items-center">
                  <Loader2 className="h-6 w-6 text-cyber-purple animate-spin" />
                </div>
              ) : !riskDist ? (
                <div className="h-48 flex justify-center items-center text-xs text-slate-500">
                  Failed to load chart metrics.
                </div>
              ) : (
                <div className="h-52 w-full text-xs font-mono">
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart
                      data={riskDist}
                      margin={{ top: 10, right: 10, left: -25, bottom: 0 }}
                    >
                      <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
                      <XAxis dataKey="category" stroke="#64748b" />
                      <YAxis stroke="#64748b" />
                      <Tooltip 
                        contentStyle={{ 
                          backgroundColor: '#121520', 
                          borderColor: '#1e293b',
                          color: '#ffffff'
                        }} 
                      />
                      <Legend iconSize={8} wrapperStyle={{ paddingTop: 10 }} />
                      <Bar name="Tokens" dataKey="tokens" fill="#06b6d4" radius={[4, 4, 0, 0]} />
                      <Bar name="Wallets" dataKey="wallets" fill="#a855f7" radius={[4, 4, 0, 0]} />
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              )}
            </div>

            <div className="border-t border-cyber-border pt-4 mt-6">
              <div className="flex justify-between items-center text-xs">
                <span className="text-slate-400">Average Risk Score</span>
                <span className="font-bold text-cyber-cyan">
                  {statsLoading ? '...' : `${stats?.avg_risk_score || 0.0}/100`}
                </span>
              </div>
            </div>
          </div>

        </div>

      </div>
    </DashboardLayout>
  );
};

export default Dashboard;
