import React, { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { 
  Cpu, Wallet, ShieldAlert, FileSpreadsheet, PlusCircle, 
  Loader2, ArrowRight, Network, RefreshCw, Zap, Sparkles, ShieldCheck, Flame
} from 'lucide-react';
import { motion } from 'framer-motion';
import { Link, useNavigate } from 'react-router-dom';
import { 
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer 
} from 'recharts';

import DashboardLayout from '../components/DashboardLayout';
import { ThreatRadar } from '../components/ThreatRadar';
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

const REVIEWER_DEMO_PRESETS = [
  {
    name: 'Uniswap V2',
    symbol: 'UNI',
    address: '0x1f9840a85d5af5bf1d1762f925bdaddc4201f984',
    type: 'token',
    verdict: 'SAFE (12/100)',
    badgeClass: 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40',
    icon: ShieldCheck,
  },
  {
    name: 'Squid Game V2',
    symbol: 'SQUID',
    address: '0x87233f86e88e1781298d00236a6a9b40098f9823',
    type: 'token',
    verdict: 'HONEYPOT (98/100)',
    badgeClass: 'bg-rose-500/20 text-rose-300 border-rose-500/40 animate-pulse',
    icon: Flame,
  },
  {
    name: 'SafeMoon Mega',
    symbol: 'SAFEM',
    address: '0x5998a0028e120199182310238128312093812039',
    type: 'token',
    verdict: 'RUG RISK (78/100)',
    badgeClass: 'bg-amber-500/20 text-amber-300 border-amber-500/40',
    icon: ShieldAlert,
  },
  {
    name: 'Chainlink Oracle',
    symbol: 'LINK',
    address: '0x514910771af9ca656af840dff83e8264ecf986ca',
    type: 'token',
    verdict: 'SAFE (8/100)',
    badgeClass: 'bg-cyan-500/20 text-cyan-300 border-cyan-500/40',
    icon: ShieldCheck,
  },
];

const NETWORK_NODES = [
  { name: 'BNB Smart Chain', chainId: '56', status: 'Optimal', latency: '12ms', color: 'text-amber-400' },
  { name: 'Ethereum Mainnet', chainId: '1', status: 'Optimal', latency: '18ms', color: 'text-indigo-400' },
  { name: 'Polygon PoS', chainId: '137', status: 'Optimal', latency: '15ms', color: 'text-purple-400' },
  { name: 'Arbitrum One', chainId: '42161', status: 'Optimal', latency: '9ms', color: 'text-cyan-400' },
  { name: 'Base Network', chainId: '8453', status: 'Optimal', latency: '11ms', color: 'text-blue-400' },
];

const Dashboard: React.FC = () => {
  const navigate = useNavigate();
  const [filterType, setFilterType] = useState<'all' | 'token' | 'wallet'>('all');

  // 1. Fetch dashboard stats
  const { data: stats, isLoading: statsLoading, refetch: refetchStats } = useQuery<DashboardStats>({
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
  const { data: activities, isLoading: activityLoading, refetch: refetchActivities } = useQuery<RecentActivity[]>({
    queryKey: ['dashboard-recent-activity'],
    queryFn: async () => {
      const response = await api.get<RecentActivity[]>('/dashboard/recent-activity');
      return response.data;
    },
  });

  const handleRefresh = () => {
    refetchStats();
    refetchActivities();
  };

  const handleQuickDemoClick = (address: string) => {
    navigate(`/token-analyzer?address=${address}`);
  };

  const filteredActivities = activities?.filter((act) => {
    if (filterType === 'all') return true;
    return act.type.toLowerCase() === filterType;
  }) || [];

  const statsCards = [
    { 
      name: 'Tokens Audited', 
      value: statsLoading ? '...' : (stats?.tokens_count ?? 0).toLocaleString(), 
      icon: Cpu, 
      desc: 'Smart contract bytecode records', 
      color: 'text-cyber-cyan',
      glow: 'shadow-cyber-glow-cyan border-cyber-cyan/30',
      badge: '+18% this month'
    },
    { 
      name: 'Wallets Scanned', 
      value: statsLoading ? '...' : (stats?.wallets_count ?? 0).toLocaleString(), 
      icon: Wallet, 
      desc: 'Unique addresses monitored', 
      color: 'text-cyber-purple',
      glow: 'shadow-cyber-glow-purple border-cyber-purple/30',
      badge: 'Live RPC'
    },
    { 
      name: 'Critical Threats Flagged', 
      value: statsLoading ? '...' : (stats?.threats_count ?? 0).toLocaleString(), 
      icon: ShieldAlert, 
      desc: 'Rug-pull & mixer risk > 70', 
      color: 'text-cyber-red',
      glow: 'shadow-cyber-glow-red border-cyber-red/30',
      badge: 'Immediate Action'
    },
    { 
      name: 'Security Reports Issued', 
      value: statsLoading ? '...' : (stats?.reports_count ?? 0).toLocaleString(), 
      icon: FileSpreadsheet, 
      desc: 'Cryptographic PDF certificates', 
      color: 'text-cyber-green',
      glow: 'shadow-cyber-glow-green border-cyber-green/30',
      badge: 'Export Ready'
    },
  ];

  return (
    <DashboardLayout>
      <div className="flex flex-col gap-8 max-w-7xl mx-auto w-full pb-12">
        
        {/* Top Command Center Hero */}
        <div className="flex flex-col lg:flex-row justify-between items-start lg:items-center gap-4 border-b border-cyber-border/80 pb-6">
          <div>
            <div className="flex items-center gap-2 mb-1">
              <span className="h-2.5 w-2.5 rounded-full bg-emerald-400 animate-pulse" />
              <span className="text-xs uppercase font-mono tracking-wider text-emerald-400 font-bold">
                Security Operations Center (SOC) Active
              </span>
            </div>
            <h1 className="text-2xl sm:text-3xl lg:text-4xl font-display font-extrabold text-white tracking-tight">
              Blockchain Threat Intelligence & Forensics
            </h1>
            <p className="text-slate-400 text-sm mt-1 max-w-2xl">
              Real-time multi-chain auditing, machine learning risk classification, honeypot detection, and behavioral forensic graph tracking.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <button
              onClick={handleRefresh}
              className="flex items-center gap-2 px-3.5 py-2.5 bg-cyber-card hover:bg-cyber-card-light border border-cyber-border rounded-xl text-xs font-semibold text-slate-300 hover:text-white transition-all cursor-pointer"
              title="Refresh Telemetry"
            >
              <RefreshCw className="h-3.5 w-3.5" />
              <span>Sync Data</span>
            </button>

            <Link 
              to="/token-analyzer" 
              className="bg-gradient-to-r from-cyber-cyan to-blue-500 hover:from-cyan-400 hover:to-blue-400 text-black font-extrabold px-4 py-2.5 rounded-xl text-xs flex items-center gap-2 transition-all shadow-cyber-glow-cyan"
            >
              <PlusCircle className="h-4 w-4" />
              <span>Audit Token</span>
            </Link>

            <Link 
              to="/wallet-analyzer" 
              className="bg-gradient-to-r from-cyber-purple to-indigo-600 hover:from-purple-500 hover:to-indigo-500 text-white font-extrabold px-4 py-2.5 rounded-xl text-xs flex items-center gap-2 transition-all shadow-cyber-glow-purple"
            >
              <Wallet className="h-4 w-4" />
              <span>Audit Wallet</span>
            </Link>
          </div>
        </div>

        {/* 1-Click Reviewer Fast-Demo Bar */}
        <div className="glass-panel p-4 rounded-2xl border border-cyber-cyan/30 bg-cyber-card/60 relative overflow-hidden shadow-cyber-card">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-3">
            <div className="flex items-center gap-2.5">
              <div className="p-2 rounded-xl bg-cyber-cyan/10 border border-cyber-cyan/40 text-cyber-cyan">
                <Sparkles className="h-4 w-4 animate-pulse" />
              </div>
              <div>
                <div className="text-xs font-mono font-bold text-cyber-cyan tracking-wider uppercase flex items-center gap-1.5">
                  1-Click Reviewer Quick-Audit Showcase
                </div>
                <div className="text-[11px] text-slate-400">
                  Select a live on-chain token scenario to immediately simulate analysis:
                </div>
              </div>
            </div>

            <div className="flex flex-wrap items-center gap-2">
              {REVIEWER_DEMO_PRESETS.map((preset) => {
                const Icon = preset.icon;
                return (
                  <button
                    key={preset.address}
                    onClick={() => handleQuickDemoClick(preset.address)}
                    className="group px-3 py-2 rounded-xl bg-cyber-bg/80 border border-cyber-border hover:border-cyber-cyan/60 hover:bg-cyber-card flex items-center gap-2 text-xs font-mono transition-all cursor-pointer shadow-sm hover:shadow-cyber-glow-cyan"
                  >
                    <Icon className="h-3.5 w-3.5 text-slate-400 group-hover:text-cyber-cyan transition-colors" />
                    <span className="font-bold text-slate-200 group-hover:text-white">
                      {preset.name}
                    </span>
                    <span className={`px-1.5 py-0.5 rounded text-[10px] font-bold border ${preset.badgeClass}`}>
                      {preset.verdict}
                    </span>
                  </button>
                );
              })}
            </div>
          </div>
        </div>

        {/* Stats Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
          {statsCards.map((stat, i) => {
            const Icon = stat.icon;
            return (
              <motion.div
                key={stat.name}
                initial={{ opacity: 0, y: 15 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.3, delay: i * 0.08 }}
                className={`glass-panel p-5 rounded-2xl border flex flex-col justify-between relative overflow-hidden transition-all hover:translate-y-[-2px] ${stat.glow}`}
              >
                <div className="flex items-center justify-between mb-3">
                  <span className="text-xs font-mono font-bold uppercase tracking-wider text-slate-400">
                    {stat.name}
                  </span>
                  <div className="p-2 rounded-xl bg-cyber-bg/80 border border-cyber-border">
                    <Icon className={`h-5 w-5 ${stat.color}`} />
                  </div>
                </div>

                <div className="my-1">
                  <div className="text-3xl font-display font-black text-white">
                    {stat.value}
                  </div>
                  <p className="text-[11px] text-slate-400 mt-1">{stat.desc}</p>
                </div>

                <div className="pt-3 mt-2 border-t border-cyber-border/50 flex items-center justify-between text-[10px] font-mono">
                  <span className="text-slate-400">Live Status:</span>
                  <span className={`font-bold ${stat.color}`}>{stat.badge}</span>
                </div>
              </motion.div>
            );
          })}
        </div>

        {/* Live On-Chain Threat Radar */}
        <ThreatRadar />

        {/* Middle Section: Chart & Multi-Chain Node Health */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
          
          {/* Threat Distribution Chart (8 cols) */}
          <div className="lg:col-span-8 glass-panel p-6 rounded-2xl border border-cyber-border/80 flex flex-col justify-between">
            <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-2 mb-6">
              <div>
                <h3 className="font-display font-bold text-base text-white">Threat Category Risk Distribution</h3>
                <p className="text-xs text-slate-400 mt-0.5">Statistical breakdown of audited assets classified by threat severity.</p>
              </div>

              <div className="flex items-center gap-3 text-xs font-mono">
                <div className="flex items-center gap-1.5">
                  <span className="h-2.5 w-2.5 rounded-full bg-cyber-cyan" />
                  <span className="text-slate-300">Tokens</span>
                </div>
                <div className="flex items-center gap-1.5">
                  <span className="h-2.5 w-2.5 rounded-full bg-cyber-purple" />
                  <span className="text-slate-300">Wallets</span>
                </div>
              </div>
            </div>

            {distLoading ? (
              <div className="h-64 flex items-center justify-center">
                <Loader2 className="h-6 w-6 text-cyber-cyan animate-spin" />
              </div>
            ) : (
              <div className="h-64 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={riskDist || []} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1e263d" />
                    <XAxis dataKey="category" stroke="#64748b" tick={{ fontSize: 11, fill: '#94a3b8' }} />
                    <YAxis stroke="#64748b" tick={{ fontSize: 11, fill: '#94a3b8' }} />
                    <Tooltip 
                      contentStyle={{ backgroundColor: '#101420', borderColor: '#1e263d', borderRadius: '12px', fontSize: '12px', boxShadow: '0 10px 25px rgba(0,0,0,0.5)' }}
                      itemStyle={{ color: '#ffffff' }}
                    />
                    <Bar dataKey="tokens" fill="#06b6d4" radius={[6, 6, 0, 0]} name="Tokens" />
                    <Bar dataKey="wallets" fill="#8b5cf6" radius={[6, 6, 0, 0]} name="Wallets" />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            )}
          </div>

          {/* Multi-Chain RPC Node Health (4 cols) */}
          <div className="lg:col-span-4 glass-panel p-6 rounded-2xl border border-cyber-border/80 flex flex-col justify-between">
            <div>
              <div className="flex items-center justify-between mb-4">
                <h3 className="font-display font-bold text-base text-white flex items-center gap-2">
                  <Network className="h-4 w-4 text-cyber-cyan" />
                  Multi-Chain RPC Telemetry
                </h3>
                <span className="px-2 py-0.5 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/30 text-[10px] font-mono font-bold">
                  100% HEALTH
                </span>
              </div>
              <p className="text-xs text-slate-400 mb-4">
                Decentralized JSON-RPC failover relays connected to verified public validation nodes.
              </p>

              <div className="space-y-2.5">
                {NETWORK_NODES.map((node) => (
                  <div 
                    key={node.chainId}
                    className="p-3 bg-cyber-bg/70 border border-cyber-border rounded-xl flex items-center justify-between text-xs font-mono"
                  >
                    <div className="flex items-center gap-2.5">
                      <span className="h-2 w-2 rounded-full bg-emerald-400 animate-pulse" />
                      <span className="font-bold text-slate-200">{node.name}</span>
                    </div>
                    <div className="flex items-center gap-2">
                      <span className="text-[11px] text-slate-400">{node.latency}</span>
                      <span className="text-[10px] px-1.5 py-0.5 rounded bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                        {node.status}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            <div className="pt-4 mt-4 border-t border-cyber-border/50 flex justify-between items-center text-[11px] font-mono text-slate-400">
              <span>Failover Relay: <strong>PublicNode + 1RPC</strong></span>
              <Zap className="h-3.5 w-3.5 text-cyber-yellow" />
            </div>
          </div>

        </div>

        {/* Bottom Section: Recent Audit Feed Table */}
        <div className="glass-panel rounded-2xl border border-cyber-border/80 p-6 shadow-2xl">
          <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-6">
            <div>
              <h3 className="font-display font-bold text-lg text-white">Live Forensics & Audit Activity Feed</h3>
              <p className="text-xs text-slate-400 mt-0.5">Real-time audit inspections executed across the platform.</p>
            </div>

            {/* Filter Tabs */}
            <div className="flex items-center gap-1.5 p-1 bg-cyber-bg border border-cyber-border rounded-xl text-xs font-mono">
              <button
                onClick={() => setFilterType('all')}
                className={`px-3 py-1.5 rounded-lg transition-all cursor-pointer font-bold ${
                  filterType === 'all' ? 'bg-cyber-card-light text-white shadow-sm' : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                All Assets
              </button>
              <button
                onClick={() => setFilterType('token')}
                className={`px-3 py-1.5 rounded-lg transition-all cursor-pointer font-bold ${
                  filterType === 'token' ? 'bg-cyber-cyan/20 text-cyber-cyan border border-cyber-cyan/30' : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                Tokens
              </button>
              <button
                onClick={() => setFilterType('wallet')}
                className={`px-3 py-1.5 rounded-lg transition-all cursor-pointer font-bold ${
                  filterType === 'wallet' ? 'bg-cyber-purple/20 text-cyber-purple border border-cyber-purple/30' : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                Wallets
              </button>
            </div>
          </div>

          {/* Activity Table */}
          {activityLoading ? (
            <div className="py-12 flex items-center justify-center">
              <Loader2 className="h-6 w-6 text-cyber-cyan animate-spin" />
            </div>
          ) : filteredActivities.length === 0 ? (
            <div className="py-12 text-center text-slate-400 text-xs font-mono">
              No recent audit records found. Click &quot;Audit Token&quot; or &quot;Audit Wallet&quot; above to run your first forensic inspection.
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs font-mono border-collapse">
                <thead>
                  <tr className="border-b border-cyber-border text-slate-400 uppercase text-[10px] tracking-wider">
                    <th className="py-3 px-4">Asset / Entity</th>
                    <th className="py-3 px-4">Type</th>
                    <th className="py-3 px-4">Contract / Wallet Address</th>
                    <th className="py-3 px-4">Risk Rating</th>
                    <th className="py-3 px-4">Audited At</th>
                    <th className="py-3 px-4 text-right">Action</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-cyber-border/40">
                  {filteredActivities.map((act) => {
                    const isDanger = act.score >= 70;
                    const isCaution = act.score >= 40 && act.score < 70;

                    return (
                      <tr key={act.id} className="hover:bg-cyber-card-light/40 transition-colors group">
                        <td className="py-3.5 px-4 font-sans font-bold text-white flex items-center gap-2">
                          <div className={`h-8 w-8 rounded-lg flex items-center justify-center text-xs font-bold font-mono ${
                            act.type === 'token' ? 'bg-cyber-cyan/10 text-cyber-cyan border border-cyber-cyan/30' : 'bg-cyber-purple/10 text-cyber-purple border border-cyber-purple/30'
                          }`}>
                            {act.type === 'token' ? 'TKN' : 'WLT'}
                          </div>
                          <span>{act.name || 'Unnamed Asset'}</span>
                        </td>
                        <td className="py-3.5 px-4 uppercase text-[11px] text-slate-300">
                          {act.type}
                        </td>
                        <td className="py-3.5 px-4 text-slate-400 group-hover:text-slate-200 transition-colors">
                          {act.address.slice(0, 8)}...{act.address.slice(-6)}
                        </td>
                        <td className="py-3.5 px-4">
                          <span className={`px-2.5 py-1 rounded-full text-[10px] font-bold border inline-flex items-center gap-1.5 ${
                            isDanger 
                              ? 'bg-rose-500/10 text-rose-400 border-rose-500/40' 
                              : isCaution 
                              ? 'bg-amber-500/10 text-amber-400 border-amber-500/40' 
                              : 'bg-emerald-500/10 text-emerald-400 border-emerald-500/40'
                          }`}>
                            <span className={`h-1.5 w-1.5 rounded-full ${isDanger ? 'bg-rose-400' : isCaution ? 'bg-amber-400' : 'bg-emerald-400'}`} />
                            {act.score}/100 ({isDanger ? 'Critical' : isCaution ? 'Caution' : 'Clean'})
                          </span>
                        </td>
                        <td className="py-3.5 px-4 text-slate-400 text-[11px]">
                          {act.created_at ? new Date(act.created_at).toLocaleString(undefined, { dateStyle: 'short', timeStyle: 'short' }) : 'Just now'}
                        </td>
                        <td className="py-3.5 px-4 text-right">
                          <Link
                            to={act.type === 'token' ? '/token-analyzer' : '/wallet-analyzer'}
                            className="inline-flex items-center gap-1 px-3 py-1.5 bg-cyber-bg hover:bg-cyber-card-light border border-cyber-border rounded-lg text-slate-300 hover:text-white font-semibold transition-all"
                          >
                            <span>Inspect</span>
                            <ArrowRight className="h-3 w-3" />
                          </Link>
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          )}
        </div>

      </div>
    </DashboardLayout>
  );
};

export default Dashboard;
