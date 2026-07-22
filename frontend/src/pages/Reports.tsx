import React, { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { FileText, Search, Loader2, Download, Trash2, AlertCircle, FileDown, CheckCircle } from 'lucide-react';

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
  const { data: reports, isLoading, error } = useQuery<ReportItem[]>({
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
      
      setSuccessMsg('Report deleted successfully.');
      setTimeout(() => setSuccessMsg(null), 3000);
    },
  });

  const handleDownload = (reportId: string, ext: 'pdf' | 'csv') => {
    const token = localStorage.getItem('token');
    const apiBase = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1';
    const url = `${apiBase}/reports/${reportId}/${ext}?token=${token}`;
    
    // Create temporary download link to trigger standard file save dialog
    const link = document.createElement('a');
    link.href = url;
    link.target = '_blank';
    link.setAttribute('download', `audit_report_${reportId}.${ext}`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  const handleDelete = (reportId: string) => {
    if (window.confirm('Are you sure you want to permanently delete this report and its associated files?')) {
      deleteMutation.mutate(reportId);
    }
  };

  // Filter reports on user search and drop down category
  const filteredReports = reports?.filter((item) => {
    const matchesSearch = item.target_address.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesType = 
      filterType === 'All' || 
      (filterType === 'Token Scans' && item.type === 'token') ||
      (filterType === 'Wallet Audits' && item.type === 'wallet');
    return matchesSearch && matchesType;
  });

  return (
    <DashboardLayout>
      <div className="flex flex-col gap-8 max-w-5xl mx-auto w-full">
        <div>
          <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white">Reports History</h1>
          <p className="text-slate-400 text-xs mt-1">Access past token and wallet analyses. Export detailed PDF safety documents or CSV transaction datasets.</p>
        </div>

        {/* Success Alert */}
        {successMsg && (
          <div className="bg-cyber-green/10 border border-cyber-green/40 rounded-lg p-3 text-xs text-cyber-green flex items-center gap-2">
            <CheckCircle className="h-4 w-4 shrink-0" />
            {successMsg}
          </div>
        )}

        {/* Filter bar */}
        <div className="glass-panel p-4 rounded-xl border border-cyber-border flex flex-col sm:flex-row gap-4">
          <div className="flex-1 relative">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
            <input
              type="text"
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              placeholder="Search target address..."
              className="w-full bg-cyber-bg border border-cyber-border rounded-lg pl-10 pr-4 py-2 text-xs text-white focus:outline-none focus:border-cyber-cyan"
            />
          </div>
          <select 
            value={filterType}
            onChange={(e) => setFilterType(e.target.value)}
            className="bg-cyber-bg border border-cyber-border rounded-lg px-4 py-2 text-xs text-slate-400 focus:outline-none"
          >
            <option>All Reports</option>
            <option>Token Scans</option>
            <option>Wallet Audits</option>
          </select>
        </div>

        {/* Reports Content */}
        {isLoading ? (
          <div className="glass-panel p-16 rounded-xl border border-cyber-border text-center flex flex-col gap-3 justify-center items-center">
            <Loader2 className="h-8 w-8 text-cyber-cyan animate-spin" />
            <span className="text-xs text-slate-400 font-mono">Loading reports database...</span>
          </div>
        ) : error ? (
          <div className="glass-panel p-6 rounded-xl border border-cyber-red/35 bg-cyber-red/5 text-center text-xs text-cyber-red flex items-center gap-2 justify-center">
            <AlertCircle className="h-4 w-4" />
            Failed to load reports. Please check your backend connection.
          </div>
        ) : !filteredReports || filteredReports.length === 0 ? (
          <div className="glass-panel p-16 rounded-xl border border-cyber-border text-center">
            <FileText className="h-12 w-12 text-slate-500 mx-auto mb-4" />
            <h3 className="font-display font-bold text-lg text-white mb-2">No Reports Found</h3>
            <p className="text-slate-400 text-sm max-w-sm mx-auto leading-relaxed">
              We couldn't find any historical audits matching your filters. Audit a token contract or wallet address to generate report downloads.
            </p>
          </div>
        ) : (
          <div className="glass-panel rounded-xl border border-cyber-border overflow-hidden">
            <div className="overflow-x-auto">
              <table className="w-full text-left border-collapse">
                <thead>
                  <tr className="border-b border-cyber-border text-xs text-cyber-text-muted uppercase font-bold bg-cyber-card/40">
                    <th className="p-4">Target Address</th>
                    <th className="p-4">Scan Type</th>
                    <th className="p-4">Safety score</th>
                    <th className="p-4">Created Time</th>
                    <th className="p-4 text-center">Export</th>
                    <th className="p-4 text-right">Actions</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-cyber-border/40 text-xs">
                  {filteredReports.map((item) => (
                    <tr key={item.id} className="hover:bg-cyber-card-light/20 transition-colors">
                      <td className="p-4 font-mono select-all text-slate-200">{item.target_address}</td>
                      <td className="p-4 font-semibold uppercase tracking-wider text-slate-400">{item.type}</td>
                      <td className="p-4">
                        <div className="flex items-center gap-2">
                          <div className="w-12 bg-cyber-bg h-1.5 rounded-full overflow-hidden">
                            <div 
                              className={`h-full rounded-full ${
                                item.risk_score > 70 ? 'bg-cyber-red' : item.risk_score > 40 ? 'bg-cyber-yellow' : 'bg-cyber-green'
                              }`} 
                              style={{ width: `${item.risk_score}%` }} 
                            />
                          </div>
                          <span className="font-bold text-slate-200">{item.risk_score}/100</span>
                        </div>
                      </td>
                      <td className="p-4 text-slate-400">
                        {new Date(item.created_at).toLocaleDateString()} {new Date(item.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                      </td>
                      <td className="p-4">
                        <div className="flex justify-center gap-2">
                          <button
                            onClick={() => handleDownload(item.id, 'pdf')}
                            title="Export PDF Document"
                            className="p-1.5 rounded bg-cyber-card-light hover:bg-cyber-card border border-cyber-border text-cyber-cyan transition-colors"
                          >
                            <Download className="h-3.5 w-3.5" />
                          </button>
                          <button
                            onClick={() => handleDownload(item.id, 'csv')}
                            title="Export CSV Dataset"
                            className="p-1.5 rounded bg-cyber-card-light hover:bg-cyber-card border border-cyber-border text-cyber-purple transition-colors"
                          >
                            <FileDown className="h-3.5 w-3.5" />
                          </button>
                        </div>
                      </td>
                      <td className="p-4 text-right">
                        <button
                          onClick={() => handleDelete(item.id)}
                          disabled={deleteMutation.isPending}
                          className="p-1.5 rounded bg-cyber-red/10 border border-cyber-red/20 text-cyber-red hover:bg-cyber-red hover:text-white transition-all disabled:opacity-50"
                        >
                          <Trash2 className="h-3.5 w-3.5" />
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}
      </div>
    </DashboardLayout>
  );
};

export default Reports;
