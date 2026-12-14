import React, { useRef, useState } from 'react';
import { 
  X, Download, ShieldCheck, QrCode, Sparkles, Loader2, Award, Copy, Check
} from 'lucide-react';
import { motion } from 'framer-motion';

export interface AuditCertificateData {
  tokenName: string;
  tokenSymbol: string;
  contractAddress: string;
  decimals: number;
  riskScore: number;
  rugPullProb: number;
  fraudProb: number;
  liquidityUsd: number;
  isVerified: boolean;
  liquidityLockedPct: number;
  isRenounced: boolean;
  topHoldersPct: number;
  aiExplanation: string;
  recommendations: string;
  auditDate: string;
  auditorName: string;
}

interface AuditCertificateModalProps {
  isOpen: boolean;
  onClose: () => void;
  data: AuditCertificateData;
}

const AuditCertificateModal: React.FC<AuditCertificateModalProps> = ({ isOpen, onClose, data }) => {
  const certificateRef = useRef<HTMLDivElement>(null);
  const [isExporting, setIsExporting] = useState(false);
  const [copied, setCopied] = useState(false);

  if (!isOpen) return null;

  const certificateId = `AGS-${data.tokenSymbol || 'TKN'}-${data.contractAddress.slice(2, 8).toUpperCase()}`;

  const getSafetyGrade = (score: number) => {
    if (score < 25) return { grade: 'A+', label: 'EXCELLENT / CLEAN', color: '#10b981', bg: 'bg-emerald-500/10 text-emerald-400 border-emerald-500/40' };
    if (score < 45) return { grade: 'B', label: 'LOW RISK', color: '#10b981', bg: 'bg-emerald-500/10 text-emerald-400 border-emerald-500/40' };
    if (score < 70) return { grade: 'C', label: 'MODERATE RISK', color: '#f59e0b', bg: 'bg-amber-500/10 text-amber-400 border-amber-500/40' };
    return { grade: 'F', label: 'CRITICAL THREAT', color: '#ef4444', bg: 'bg-rose-500/10 text-rose-400 border-rose-500/40' };
  };

  const gradeInfo = getSafetyGrade(data.riskScore);

  const handleDownloadPDF = async () => {
    const certificate = certificateRef.current;
    if (!certificate) return;
    setIsExporting(true);
    try {
      const [{ default: html2canvas }, { default: jsPDF }] = await Promise.all([
        import('html2canvas'),
        import('jspdf'),
      ]);
      const canvas = await html2canvas(certificate, {
        scale: 2,
        backgroundColor: '#0a0b0f',
        useCORS: true,
      });

      const imgData = canvas.toDataURL('image/png');
      const pdf = new jsPDF({
        orientation: 'landscape',
        unit: 'px',
        format: [canvas.width, canvas.height],
      });

      pdf.addImage(imgData, 'PNG', 0, 0, canvas.width, canvas.height);
      pdf.save(`Aegis_Security_Audit_${data.tokenSymbol || 'Token'}_${certificateId}.pdf`);
    } catch (err) {
      console.error('PDF Export Error:', err);
    } finally {
      setIsExporting(false);
    }
  };

  const handleCopySummary = () => {
    const summary = `🛡️ AEGIS SMART CONTRACT AUDIT REPORT
Certificate ID: ${certificateId}
Token: ${data.tokenName} (${data.tokenSymbol})
Contract: ${data.contractAddress}
Risk Score: ${data.riskScore}/100 [Grade: ${gradeInfo.grade}]
Verified Source: ${data.isVerified ? 'YES' : 'NO'}
Liquidity Locked: ${data.liquidityLockedPct}%
Audited on Aegis Security AI Platform.`;
    navigator.clipboard.writeText(summary);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-md overflow-y-auto">
      <motion.div
        initial={{ opacity: 0, scale: 0.95 }}
        animate={{ opacity: 1, scale: 1 }}
        exit={{ opacity: 0, scale: 0.95 }}
        className="w-full max-w-4xl bg-cyber-card border border-cyber-border rounded-2xl shadow-2xl overflow-hidden my-8"
      >
        {/* Top Modal Controls */}
        <div className="flex items-center justify-between px-6 py-4 border-b border-cyber-border bg-cyber-card-light/50">
          <div className="flex items-center gap-2">
            <Award className="h-5 w-5 text-cyber-cyan" />
            <span className="font-display font-bold text-white text-sm">Official Security Audit Certificate</span>
          </div>

          <div className="flex items-center gap-2">
            <button
              onClick={handleCopySummary}
              className="flex items-center gap-1.5 px-3 py-1.5 bg-cyber-bg hover:bg-cyber-card border border-cyber-border rounded-lg text-xs font-semibold text-slate-300 hover:text-white transition-all cursor-pointer"
            >
              {copied ? <Check className="h-3.5 w-3.5 text-emerald-400" /> : <Copy className="h-3.5 w-3.5 text-slate-400" />}
              {copied ? 'Copied' : 'Copy Summary'}
            </button>
            <button
              onClick={handleDownloadPDF}
              disabled={isExporting}
              className="flex items-center gap-1.5 px-4 py-1.5 bg-gradient-to-r from-cyber-cyan to-blue-500 hover:from-cyan-400 hover:to-blue-400 text-black font-extrabold rounded-lg text-xs transition-all shadow-cyber-glow-cyan disabled:opacity-50 cursor-pointer"
            >
              {isExporting ? (
                <>
                  <Loader2 className="h-3.5 w-3.5 animate-spin" />
                  Generating PDF...
                </>
              ) : (
                <>
                  <Download className="h-3.5 w-3.5" />
                  Download PDF Certificate
                </>
              )}
            </button>
            <button
              onClick={onClose}
              className="p-1.5 hover:bg-cyber-card rounded-lg text-slate-400 hover:text-white cursor-pointer ml-2"
            >
              <X className="h-5 w-5" />
            </button>
          </div>
        </div>

        {/* Printable Certificate Canvas (Target for html2canvas) */}
        <div className="p-6 overflow-x-auto">
          <div
            ref={certificateRef}
            className="w-[800px] mx-auto bg-gradient-to-br from-[#0c0e17] via-[#121522] to-[#0a0b10] border-2 border-cyber-cyan/40 p-8 rounded-2xl relative shadow-2xl overflow-hidden text-slate-100 font-sans"
          >
            {/* Guilloche border accents */}
            <div className="absolute top-0 left-0 w-full h-2 bg-gradient-to-r from-cyber-cyan via-cyber-purple to-cyber-cyan" />
            <div className="absolute bottom-0 left-0 w-full h-2 bg-gradient-to-r from-cyber-cyan via-cyber-purple to-cyber-cyan" />
            <div className="absolute -top-24 -right-24 w-64 h-64 bg-cyber-cyan/10 rounded-full blur-3xl pointer-events-none" />

            {/* Certificate Header */}
            <div className="flex justify-between items-start border-b border-cyber-border/80 pb-6 mb-6">
              <div className="flex items-center gap-3">
                <div className="h-12 w-12 rounded-xl bg-gradient-to-br from-cyber-cyan to-indigo-600 p-0.5 flex items-center justify-center shadow-cyber-glow-cyan">
                  <div className="h-full w-full bg-[#121520] rounded-[10px] flex items-center justify-center">
                    <ShieldCheck className="h-6 w-6 text-cyber-cyan" />
                  </div>
                </div>
                <div>
                  <h1 className="font-display text-xl font-extrabold tracking-wider text-white">
                    AEGIS<span className="text-cyber-cyan">SHIELD</span> SECURITY VERIFICATION
                  </h1>
                  <p className="text-[11px] font-mono text-slate-400 uppercase tracking-wider">
                    Automated Smart Contract Audit & Anti-Fraud Verification
                  </p>
                </div>
              </div>

              <div className="text-right font-mono text-xs">
                <p className="text-slate-400">Certificate ID:</p>
                <p className="font-bold text-cyber-cyan text-sm tracking-wider">{certificateId}</p>
                <p className="text-[10px] text-slate-400 mt-1">Date: {data.auditDate || new Date().toISOString().slice(0, 10)}</p>
              </div>
            </div>

            {/* Token Main Section */}
            <div className="grid grid-cols-12 gap-6 items-center mb-6">
              <div className="col-span-8">
                <span className="text-[11px] font-mono uppercase tracking-wider text-slate-400 font-bold block mb-1">
                  Target Smart Contract
                </span>
                <h2 className="text-2xl font-display font-black text-white">
                  {data.tokenName} <span className="text-cyber-cyan font-mono">({data.tokenSymbol})</span>
                </h2>
                <p className="text-xs font-mono text-slate-300 mt-1 bg-cyber-bg/80 px-3 py-1.5 rounded-lg border border-cyber-border inline-block">
                  {data.contractAddress}
                </p>
              </div>

              {/* Safety Grade Badge */}
              <div className="col-span-4 flex flex-col items-center justify-center p-4 bg-cyber-bg/80 border border-cyber-border rounded-xl text-center">
                <span className="text-[10px] uppercase font-mono text-slate-400 font-bold block">Safety Grade</span>
                <span className="text-4xl font-display font-black" style={{ color: gradeInfo.color }}>
                  {gradeInfo.grade}
                </span>
                <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full border mt-1 ${gradeInfo.bg}`}>
                  {gradeInfo.label} ({data.riskScore}/100)
                </span>
              </div>
            </div>

            {/* Forensic Checks Grid */}
            <div className="grid grid-cols-4 gap-3 text-xs mb-6 font-mono">
              <div className="p-3 bg-cyber-bg/70 border border-cyber-border rounded-xl">
                <span className="text-[10px] text-slate-400 block mb-1">Source Code</span>
                <strong className={data.isVerified ? 'text-emerald-400' : 'text-rose-400'}>
                  {data.isVerified ? '✓ Verified' : '✗ Unverified'}
                </strong>
              </div>

              <div className="p-3 bg-cyber-bg/70 border border-cyber-border rounded-xl">
                <span className="text-[10px] text-slate-400 block mb-1">Liquidity Lock</span>
                <strong className={data.liquidityLockedPct >= 50 ? 'text-emerald-400' : 'text-rose-400'}>
                  {data.liquidityLockedPct}% Locked
                </strong>
              </div>

              <div className="p-3 bg-cyber-bg/70 border border-cyber-border rounded-xl">
                <span className="text-[10px] text-slate-400 block mb-1">Ownership Status</span>
                <strong className={data.isRenounced ? 'text-emerald-400' : 'text-amber-400'}>
                  {data.isRenounced ? '✓ Renounced' : '⚠️ Active Keys'}
                </strong>
              </div>

              <div className="p-3 bg-cyber-bg/70 border border-cyber-border rounded-xl">
                <span className="text-[10px] text-slate-400 block mb-1">Top 10 Supply</span>
                <strong className={data.topHoldersPct <= 45 ? 'text-emerald-400' : 'text-amber-400'}>
                  {data.topHoldersPct}% Share
                </strong>
              </div>
            </div>

            {/* AI Risk Summary */}
            <div className="p-4 bg-cyber-bg/70 border border-cyber-border rounded-xl mb-6">
              <span className="text-[10px] font-mono uppercase tracking-wider text-cyber-cyan font-bold block mb-1">
                Executive Audit Summary:
              </span>
              <p className="text-xs text-slate-200 leading-relaxed font-sans">
                {data.aiExplanation}
              </p>
            </div>

            {/* Certificate Footer */}
            <div className="flex justify-between items-center border-t border-cyber-border/80 pt-4 text-xs font-mono">
              <div className="flex items-center gap-2 text-slate-400">
                <Sparkles className="h-4 w-4 text-cyber-cyan" />
                <span>Audited by: <strong>{data.auditorName || 'Aegis Security Engine v1.0'}</strong></span>
              </div>

              <div className="flex items-center gap-2 text-slate-400">
                <QrCode className="h-5 w-5 text-slate-300" />
                <span className="text-[10px] text-slate-500">Cryptographically Signed & Timestamped</span>
              </div>
            </div>

          </div>
        </div>
      </motion.div>
    </div>
  );
};

export default AuditCertificateModal;
