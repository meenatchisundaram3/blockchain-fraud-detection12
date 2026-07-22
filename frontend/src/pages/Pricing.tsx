import React from 'react';
import { Link } from 'react-router-dom';
import { Shield, ArrowLeft, Check } from 'lucide-react';

const Pricing: React.FC = () => {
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

      <main className="flex-1 max-w-5xl mx-auto px-6 py-16 w-full">
        <h1 className="font-display text-3xl md:text-5xl font-extrabold text-white mb-6 text-center">Flexible Plan Tiers</h1>
        <p className="text-slate-400 text-lg leading-relaxed mb-16 text-center max-w-2xl mx-auto">
          Choose the right tier for your auditing requirements. Standard plan features are fully operational in this demo.
        </p>

        <div className="grid md:grid-cols-3 gap-8">
          {/* Free Tier */}
          <div className="glass-panel p-8 rounded-xl border border-cyber-border flex flex-col justify-between">
            <div>
              <span className="text-cyber-cyan text-xs font-bold uppercase tracking-wider block mb-2">Individual</span>
              <h3 className="text-2xl font-display font-bold text-white mb-2">Free Plan</h3>
              <p className="text-slate-400 text-xs mb-6">Basic token and wallet auditing checks.</p>
              <div className="text-3xl font-display font-bold text-white mb-6">$0<span className="text-sm font-normal text-slate-400">/mo</span></div>
              
              <ul className="space-y-3 text-xs text-slate-300">
                <li className="flex items-center gap-2"><Check className="h-4 w-4 text-cyber-cyan" /> 5 Token Scans per day</li>
                <li className="flex items-center gap-2"><Check className="h-4 w-4 text-cyber-cyan" /> Basic Risk Scoring</li>
                <li className="flex items-center gap-2"><Check className="h-4 w-4 text-cyber-cyan" /> Public API access only</li>
              </ul>
            </div>
            <Link to="/register" className="mt-8 bg-cyber-card-light hover:bg-cyber-card border border-cyber-border text-white text-center py-2.5 rounded-lg font-bold text-sm transition-colors">
              Get Started
            </Link>
          </div>

          {/* Pro Tier (Popular) */}
          <div className="glass-panel p-8 rounded-xl border-2 border-cyber-accent flex flex-col justify-between relative shadow-cyber-glow-purple">
            <div className="absolute top-0 right-1/2 translate-x-1/2 -translate-y-1/2 bg-cyber-accent text-white px-3 py-1 rounded-full text-[10px] font-bold uppercase tracking-wider">
              Most Popular
            </div>
            <div>
              <span className="text-cyber-purple text-xs font-bold uppercase tracking-wider block mb-2">Developer</span>
              <h3 className="text-2xl font-display font-bold text-white mb-2">Pro Plan</h3>
              <p className="text-slate-400 text-xs mb-6">Full auditing details, exports, and ML history.</p>
              <div className="text-3xl font-display font-bold text-white mb-6">$49<span className="text-sm font-normal text-slate-400">/mo</span></div>
              
              <ul className="space-y-3 text-xs text-slate-300">
                <li className="flex items-center gap-2"><Check className="h-4 w-4 text-cyber-purple" /> Unlimited Token & Wallet Scans</li>
                <li className="flex items-center gap-2"><Check className="h-4 w-4 text-cyber-purple" /> Advanced ML Risk Breakdowns</li>
                <li className="flex items-center gap-2"><Check className="h-4 w-4 text-cyber-purple" /> PDF Audit Report Exports</li>
                <li className="flex items-center gap-2"><Check className="h-4 w-4 text-cyber-purple" /> CSV Transaction Data exports</li>
              </ul>
            </div>
            <Link to="/register" className="mt-8 bg-cyber-accent hover:bg-indigo-500 text-white text-center py-2.5 rounded-lg font-bold text-sm transition-all shadow-cyber-glow-purple">
              Start Free Trial
            </Link>
          </div>

          {/* Enterprise Tier */}
          <div className="glass-panel p-8 rounded-xl border border-cyber-border flex flex-col justify-between">
            <div>
              <span className="text-cyber-green text-xs font-bold uppercase tracking-wider block mb-2">Organization</span>
              <h3 className="text-2xl font-display font-bold text-white mb-2">Enterprise</h3>
              <p className="text-slate-400 text-xs mb-6">Direct APIs and dedicated model servers.</p>
              <div className="text-3xl font-display font-bold text-white mb-6">$299<span className="text-sm font-normal text-slate-400">/mo</span></div>
              
              <ul className="space-y-3 text-xs text-slate-300">
                <li className="flex items-center gap-2"><Check className="h-4 w-4 text-cyber-green" /> Custom Risk Parameter Tweaking</li>
                <li className="flex items-center gap-2"><Check className="h-4 w-4 text-cyber-green" /> Direct API Endpoint Integrations</li>
                <li className="flex items-center gap-2"><Check className="h-4 w-4 text-cyber-green" /> Dedicated Support Channel</li>
                <li className="flex items-center gap-2"><Check className="h-4 w-4 text-cyber-green" /> Custom Model training support</li>
              </ul>
            </div>
            <a href="mailto:sales@aegisshield.io" className="mt-8 bg-cyber-card-light hover:bg-cyber-card border border-cyber-border text-white text-center py-2.5 rounded-lg font-bold text-sm transition-colors">
              Contact Sales
            </a>
          </div>
        </div>
      </main>

      <footer className="border-t border-cyber-border py-8 text-center text-xs text-cyber-text-muted mt-auto">
        <p>&copy; {new Date().getFullYear()} AegisShield. Final Year Engineering Project.</p>
      </footer>
    </div>
  );
};

export default Pricing;
