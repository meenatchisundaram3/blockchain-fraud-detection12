import React from 'react';
import { Link } from 'react-router-dom';
import { Shield, ArrowLeft, Mail, Code, Users } from 'lucide-react';

const About: React.FC = () => {
  return (
    <div className="min-h-screen bg-cyber-bg text-slate-100 flex flex-col font-sans">
      <header className="border-b border-cyber-border py-4 px-6 md:px-12 flex justify-between items-center glass-panel">
        <Link to="/" className="flex items-center gap-2 text-slate-400 hover:text-white transition-colors text-sm font-medium">
          <ArrowLeft className="h-4 w-4" /> Back to Home
        </Link>
        <div className="flex items-center gap-2">
          <Shield className="h-6 w-6 text-cyber-cyan" />
          <span className="font-display font-bold tracking-wider text-white">AEGIS<span className="text-cyber-cyan">SHIELD</span></span>
        </div>
      </header>

      <main className="flex-1 max-w-3xl mx-auto px-6 py-16">
        <h1 className="font-display text-3xl md:text-5xl font-extrabold text-white mb-6">About AegisShield</h1>
        <p className="text-slate-300 text-lg leading-relaxed mb-8">
          AegisShield is an advanced AI-driven cryptocurrency fraud and rug pull detection platform. It is engineered to bridge the gap between blockchain forensics and machine learning.
        </p>

        <div className="border border-cyber-border rounded-xl p-8 bg-cyber-card/50 glass-panel mb-12">
          <h2 className="text-xl font-display font-bold text-white mb-4 flex items-center gap-2">
            <Users className="h-5 w-5 text-cyber-cyan" /> Project Objectives
          </h2>
          <ul className="space-y-3 text-slate-300 text-sm list-disc pl-5">
            <li>Build automated smart contract safety verification audits.</li>
            <li>Train predictive Machine Learning models to calculate rug pull risk scores.</li>
            <li>Incorporate blockchain API analysis from Etherscan and CoinGecko.</li>
            <li>Examine wallet behavior patterns for syndicates or malicious developer transfers.</li>
            <li>Provide plain-English AI risk explanations for normal investors.</li>
          </ul>
        </div>

        <h2 className="text-2xl font-display font-bold text-white mb-4">Platform Stack</h2>
        <div className="grid grid-cols-2 md:grid-cols-3 gap-4 text-xs font-semibold mb-12">
          <div className="bg-cyber-card border border-cyber-border p-4 rounded-lg text-center">
            <span className="text-cyber-cyan block mb-1">FRONTEND</span>
            <span className="text-slate-400">React 19 & Vite</span>
          </div>
          <div className="bg-cyber-card border border-cyber-border p-4 rounded-lg text-center">
            <span className="text-cyber-purple block mb-1">BACKEND</span>
            <span className="text-slate-400">FastAPI & SQLAlchemy</span>
          </div>
          <div className="bg-cyber-card border border-cyber-border p-4 rounded-lg text-center">
            <span className="text-cyber-green block mb-1">AI MODEL</span>
            <span className="text-slate-400">XGBoost & Scikit-learn</span>
          </div>
        </div>

        <h2 className="text-2xl font-display font-bold text-white mb-4">Contact & Support</h2>
        <p className="text-slate-400 text-sm leading-relaxed mb-6">
          This platform was developed as an engineering capstone startup MVP. If you have questions regarding integration or model weights, reach out to the project team.
        </p>
        <div className="flex gap-4">
          <a href="mailto:support@aegisshield.io" className="bg-cyber-card border border-cyber-border hover:bg-cyber-card-light px-4 py-2 rounded-md text-sm font-semibold flex items-center gap-2 transition-colors">
            <Mail className="h-4 w-4 text-cyber-cyan" /> support@aegisshield.io
          </a>
          <a href="https://github.com" target="_blank" rel="noopener noreferrer" className="bg-cyber-card border border-cyber-border hover:bg-cyber-card-light px-4 py-2 rounded-md text-sm font-semibold flex items-center gap-2 transition-colors">
            <Code className="h-4 w-4 text-cyber-purple" /> GitHub Code
          </a>
        </div>
      </main>

      <footer className="border-t border-cyber-border py-8 text-center text-xs text-cyber-text-muted mt-auto">
        <p>&copy; {new Date().getFullYear()} AegisShield. Final Year Engineering Project.</p>
      </footer>
    </div>
  );
};

export default About;
