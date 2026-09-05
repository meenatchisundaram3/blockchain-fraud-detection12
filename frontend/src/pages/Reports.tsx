import React, { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { 
  Search, Loader2, Download, Trash2, 
  FileSpreadsheet, CheckCircle, Filter, RefreshCw
} from 'lucide-react';
import { motion } from 'framer-motion';

import DashboardLayout from '../components/DashboardLayout';
import { api } from '../services/api';

interface ReportItem {
  id: string;
  type: string;
  target_address: string;
  risk_score: number;
  created_at: string;
}

const Reports: React.FC = () => {
  const queryClient = useQueryClient();
  const [searchTerm, setSearchTerm] = useState('');
  const [filterType, setFilterType] = useState('All');
  const [successMsg, setSuccessMsg] = useState<string | null>(null);

  // 1. Fetch user reports list
  const { data: reports, isLoading, refetch } = useQuery<ReportItem[]>({
    queryKey: ['reports-history'],
    queryFn: async () => {
      const response = await api.get<ReportItem[]>('/reports');
      return response.data;
    },
  });

  // 2. Delete report mutation
  const deleteMutation = useMutation<void, any, string>({
    mutationFn: async (reportId: string) => {
      await api.delete(`/reports/${reportId}`);
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['reports-history'] });
      queryClient.invalidateQueries({ queryKey: ['dashboard-stats'] });
      queryClient.invalidateQueries({ queryKey: ['dashboard-recent-activity'] });
      
      setSuccessMsg('Audit report removed successfully.');
      setTimeout(() => setSuccessMsg(null), 3000);
    },
  });

  const handleDownload = async (reportId: string, ext: 'pdf' | 'csv') => {
    try {
      const response = await api.get(`/reports/${reportId}/${ext}`, {
        responseType: 'blob',
      });
      
      const blob = new Blob([response.data], {
        type: ext === 'pdf' ? 'application/pdf' : 'text/csv',
      });
      
      const url = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `audit_report_${reportId}.${ext}`);
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      window.URL.revokeObjectURL(url);
    } catch (err) {
      console.error('Download failed:', err);
      alert('Failed to download audit report. Please check your network connection.');
    }
  };

  const handleDelete = (reportId: string) => {
    if (window.confirm('Are you sure you want to permanently delete this audit record?')) {
      deleteMutation.mutate(reportId);
    }
  };

  const filteredReports = reports?.filter((item) => {
    const matchesSearch = item.target_address.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesType = 
      filterType === 'All' || 
      (filterType === 'Tokens' && item.type === 'token') ||
      (filterType === 'Wallets' && item.type === 'wallet');
    return matchesSearch && matchesType;
  }) || [];

  return (
    <DashboardLayout>
      <div className="flex flex-col gap-8 max-w-7xl mx-auto w-full pb-12">
        {/* Header Title */}
        <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 border-b border-cyber-border/80 pb-6">
          <div>
            <div className="flex items-center gap-2 mb-1">
              <span className="h-2 w-2 rounded-full bg-cyber-green animate-pulse" />
              <span className="text-xs uppercase font-mono tracking-wider text-cyber-green font-bold">
                Security Compliance & Audit Archive
              </span>
            </div>
            <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white tracking-tight">
              Audit Reports & Forensic Records
            </h1>
            <p className="text-slate-400 text-sm mt-1">
              Review historical smart contract evaluations, download official security certificates, and export CSV forensic logs.
            </p>
          </div>

          <div className="flex items-center gap-3">
            <button
              onClick={() => refetch()}
              className="flex items-center gap-2 px-3.5 py-2 bg-cyber-card hover:bg-cyber-card-light border border-cyber-border rounded-xl text-xs font-semibold text-slate-300 hover:text-white transition-all cursor-pointer"
            >
              <RefreshCw className="h-3.5 w-3.5" />
              <span>Refresh Records</span>
            </button>
          </div>
        </div>

        {/* Success Alert */}
        {successMsg && (
          <motion.div
            initial={{ opacity: 0, y: -5 }}
            animate={{ opacity: 1, y: 0 }}
            className="bg-emerald-500/10 border border-emerald-500/40 rounded-xl p-3.5 text-xs text-emerald-300 flex items-center gap-2"
          >
            <CheckCircle className="h-4 w-4 shrink-0 text-emerald-400" />
            <span>{successMsg}</span>
          </motion.div>
        )}

        {/* Search & Filtering Controls */}
        <div className="glass-panel p-4 rounded-2xl border border-cyber-border/80 flex flex-col sm:flex-row gap-4 items-center justify-between shadow-xl">
          <div className="relative w-full sm:max-w-md">
            <Search className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
            <input
              type="text"
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              placeholder="Search by contract or wallet address (0x...)"
              className="w-full bg-cyber-bg/90 border border-cyber-border focus:border-cyber-cyan rounded-xl pl-10 pr-4 py-2.5 text-xs text-white font-mono placeholder:text-slate-500 focus:outline-none transition-all shadow-inner"
            />
          </div>

          <div className="flex items-center gap-2 w-full sm:w-auto">
            <Filter className="h-3.5 w-3.5 text-slate-400 hidden sm:block" />
            <div className="flex items-center gap-1 bg-cyber-bg border border-cyber-border rounded-xl p-1 text-xs font-mono w-full sm:w-auto">
              {['All', 'Tokens', 'Wallets'].map((cat) => (
                <button
                  key={cat}
                  onClick={() => setFilterType(cat)}
                  className={`flex-1 sm:flex-none px-3.5 py-1.5 rounded-lg font-bold transition-all cursor-pointer ${
                    filterType === cat ? 'bg-cyber-card-light text-white shadow-sm' : 'text-slate-400 hover:text-slate-200'
                  }`}
                >
                  {cat}
                </button>
              ))}
            </div>
          </div>
        </div>

        {/* Reports Archive Table */}
        <div className="glass-panel rounded-2xl border border-cyber-border/80 p-6 shadow-2xl">
          {isLoading ? (
            <div className="py-16 flex flex-col items-center justify-center gap-3">
              <Loader2 className="h-6 w-6 text-cyber-cyan animate-spin" />
              <span className="text-xs text-slate-400 font-mono">Loading audit repository...</span>
            </div>
          ) : filteredReports.length === 0 ? (
            <div className="py-16 text-center text-slate-400 text-xs font-mono">
              No audit reports matching your filter criteria. Run an audit in Token or Wallet analyzer to generate records.
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs font-mono border-collapse">
                <thead>
                  <tr className="border-b border-cyber-border text-slate-400 uppercase text-[10px] tracking-wider">
                    <th className="py-3.5 px-4">Asset Type</th>
                    <th className="py-3.5 px-4">Address</th>
                    <th className="py-3.5 px-4">Risk Rating</th>
                    <th className="py-3.5 px-4">Generated At</th>
                    <th className="py-3.5 px-4 text-center">Export Certificate</th>
                    <th className="py-3.5 px-4 text-right">Manage</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-cyber-border/40">
                  {filteredReports.map((report) => {
                    const isDanger = report.risk_score >= 70;
                    const isCaution = report.risk_score >= 40 && report.risk_score < 70;
                    const isToken = report.type === 'token';

                    return (
                      <tr key={report.id} className="hover:bg-cyber-card-light/40 transition-colors group">
                        <td className="py-4 px-4 font-sans font-bold text-white flex items-center gap-2.5">
                          <div className={`h-8 w-8 rounded-lg flex items-center justify-center text-xs font-bold font-mono ${
                            isToken ? 'bg-cyber-cyan/10 text-cyber-cyan border border-cyber-cyan/30' : 'bg-cyber-purple/10 text-cyber-purple border border-cyber-purple/30'
                          }`}>
                            {isToken ? 'TKN' : 'WLT'}
                          </div>
                          <span className="capitalize">{report.type} Audit</span>
                        </td>
                        <td className="py-4 px-4 text-slate-300 font-mono group-hover:text-white transition-colors">
                          {report.target_address}
                        </td>
                        <td className="py-4 px-4">
                          <span className={`px-2.5 py-1 rounded-full text-[10px] font-bold border inline-flex items-center gap-1.5 ${
                            isDanger 
                              ? 'bg-rose-500/10 text-rose-400 border-rose-500/40' 
                              : isCaution 
                              ? 'bg-amber-500/10 text-amber-400 border-amber-500/40' 
                              : 'bg-emerald-500/10 text-emerald-400 border-emerald-500/40'
                          }`}>
                            <span className={`h-1.5 w-1.5 rounded-full ${isDanger ? 'bg-rose-400' : isCaution ? 'bg-amber-400' : 'bg-emerald-400'}`} />
                            {report.risk_score}/100
                          </span>
                        </td>
                        <td className="py-4 px-4 text-slate-400 text-[11px]">
                          {report.created_at ? new Date(report.created_at).toLocaleString(undefined, { dateStyle: 'short', timeStyle: 'short' }) : 'Recent'}
                        </td>
                        <td className="py-4 px-4 text-center">
                          <div className="inline-flex items-center gap-1.5">
                            <button
                              onClick={() => handleDownload(report.id, 'pdf')}
                              className="px-2.5 py-1 bg-cyber-bg hover:bg-cyber-card-light border border-cyber-border rounded-lg text-cyber-cyan font-bold text-[11px] flex items-center gap-1 transition-all cursor-pointer"
                              title="Download PDF Certificate"
                            >
                              <Download className="h-3 w-3" />
                              <span>PDF</span>
                            </button>
                            <button
                              onClick={() => handleDownload(report.id, 'csv')}
                              className="px-2.5 py-1 bg-cyber-bg hover:bg-cyber-card-light border border-cyber-border rounded-lg text-slate-300 font-bold text-[11px] flex items-center gap-1 transition-all cursor-pointer"
                              title="Download CSV Dataset"
                            >
                              <FileSpreadsheet className="h-3 w-3" />
                              <span>CSV</span>
                            </button>
                          </div>
                        </td>
                        <td className="py-4 px-4 text-right">
                          <button
                            onClick={() => handleDelete(report.id)}
                            disabled={deleteMutation.isPending}
                            className="p-1.5 text-slate-500 hover:text-rose-400 hover:bg-rose-500/10 rounded-lg transition-colors cursor-pointer"
                            title="Delete Report"
                          >
                            <Trash2 className="h-4 w-4" />
                          </button>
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

export default Reports;
