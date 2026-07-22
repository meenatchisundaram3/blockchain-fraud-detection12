import React from 'react';
import { Link } from 'react-router-dom';
import { Shield, Cpu, Activity, ArrowRight, Lock } from 'lucide-react';
import { motion } from 'framer-motion';

const Landing: React.FC = () => {
  return (
    <div className="min-h-screen bg-cyber-bg text-slate-100 flex flex-col font-sans">
      {/* Header */}
      <header className="border-b border-cyber-border py-4 px-6 md:px-12 flex justify-between items-center glass-panel sticky top-0 z-50">
        <div className="flex items-center gap-2">
          <Shield className="h-8 w-8 text-cyber-cyan filter drop-shadow-[0_0_8px_rgba(6,182,212,0.5)]" />
          <span className="font-display font-bold text-xl tracking-wider text-white">AEGIS<span className="text-cyber-cyan">SHIELD</span></span>
        </div>
        <nav className="hidden md:flex gap-8 text-sm font-medium">
          <Link to="/" className="text-white hover:text-cyber-cyan transition-colors">Home</Link>
          <Link to="/features" className="text-slate-400 hover:text-white transition-colors">Features</Link>
          <Link to="/about" className="text-slate-400 hover:text-white transition-colors">About</Link>
          <Link to="/pricing" className="text-slate-400 hover:text-white transition-colors">Pricing</Link>
        </nav>
        <div className="flex items-center gap-4">
          <Link to="/login" className="text-sm font-medium text-slate-300 hover:text-white transition-colors">Login</Link>
          <Link to="/register" className="bg-cyber-cyan hover:bg-cyan-500 text-black px-4 py-2 rounded-md font-semibold text-sm transition-all shadow-cyber-glow-cyan">Get Started</Link>
        </div>
      </header>

      {/* Hero Section */}
      <main className="flex-1 flex flex-col items-center justify-center text-center px-6 py-20 max-w-5xl mx-auto relative">
        {/* Background Gradients */}
        <div className="absolute top-1/4 left-1/4 -translate-x-1/2 -translate-y-1/2 w-72 h-72 bg-cyber-cyan/10 rounded-full blur-3xl -z-10 pointer-events-none" />
        <div className="absolute bottom-1/4 right-1/4 translate-x-1/2 translate-y-1/2 w-72 h-72 bg-cyber-purple/10 rounded-full blur-3xl -z-10 pointer-events-none" />

        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-cyber-card border border-cyber-border text-xs text-cyber-cyan mb-8"
        >
          <Lock className="h-3 w-3" />
          Next-Generation Crypto Security & Fraud Detection Platform
        </motion.div>

        <motion.h1
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.1 }}
          className="text-4xl md:text-6xl font-display font-extrabold tracking-tight leading-tight text-white mb-6"
        >
          Audit Smart Contracts & Wallets with <span className="text-transparent bg-clip-text bg-gradient-to-r from-cyber-cyan via-indigo-400 to-cyber-purple">AI Precision</span>
        </motion.h1>

        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.2 }}
          className="text-slate-400 text-lg md:text-xl max-w-2xl mb-10 leading-relaxed"
        >
          AegisShield scans cryptocurrency tokens and wallet behaviors using machine learning to protect you from rug pulls, malicious functions, and transaction threats in real-time.
        </motion.p>

        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.3 }}
          className="flex flex-col sm:flex-row gap-4 justify-center w-full max-w-md mb-16"
        >
          <Link to="/register" className="bg-gradient-to-r from-cyber-cyan to-indigo-500 hover:from-cyan-400 hover:to-indigo-400 text-black sm:text-lg px-8 py-3 rounded-lg font-bold flex items-center justify-center gap-2 transition-all shadow-cyber-glow-cyan">
            Start Free Audit <ArrowRight className="h-5 w-5" />
          </Link>
          <Link to="/features" className="glass-panel hover:bg-cyber-card-light text-white sm:text-lg px-8 py-3 rounded-lg font-bold border border-cyber-border transition-colors">
            See Features
          </Link>
        </motion.div>

        {/* Feature Grid */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.4 }}
          className="grid md:grid-cols-3 gap-6 w-full text-left"
        >
          <div className="glass-panel glass-panel-hover p-6 rounded-xl border border-cyber-border">
            <Cpu className="h-10 w-10 text-cyber-cyan mb-4" />
            <h3 className="font-display font-semibold text-lg text-white mb-2">AI Risk Scoring</h3>
            <p className="text-slate-400 text-sm leading-relaxed">Multi-layered machine learning model scoring risk probability from 0 to 100 instantly.</p>
          </div>
          <div className="glass-panel glass-panel-hover p-6 rounded-xl border border-cyber-border">
            <Shield className="h-10 w-10 text-cyber-purple mb-4" />
            <h3 className="font-display font-semibold text-lg text-white mb-2">Rug Pull Detector</h3>
            <p className="text-slate-400 text-sm leading-relaxed">Examines contract code, locked liquidity variables, renounced status, and creator wallet details.</p>
          </div>
          <div className="glass-panel glass-panel-hover p-6 rounded-xl border border-cyber-border">
            <Activity className="h-10 w-10 text-cyber-green mb-4" />
            <h3 className="font-display font-semibold text-lg text-white mb-2">Wallet Behavior Analysis</h3>
            <p className="text-slate-400 text-sm leading-relaxed">Audits addresses for high-frequency transfers, gas patterns, and interactions with malicious contracts.</p>
          </div>
        </motion.div>
      </main>

      {/* Footer */}
      <footer className="border-t border-cyber-border py-8 text-center text-xs text-cyber-text-muted mt-20">
        <p>&copy; {new Date().getFullYear()} AegisShield. Final Year Engineering Project. All rights reserved.</p>
      </footer>
    </div>
  );
};

export default Landing;
