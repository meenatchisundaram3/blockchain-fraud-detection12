import React from 'react';
import { Link } from 'react-router-dom';
import { Shield, ArrowLeft, BarChart3, Database, Key, CheckCircle, Zap } from 'lucide-react';

const Features: React.FC = () => {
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

      <main className="flex-1 max-w-4xl mx-auto px-6 py-16 w-full">
        <h1 className="font-display text-3xl md:text-5xl font-extrabold text-white mb-6 text-center">Platform Core Features</h1>
        <p className="text-slate-400 text-lg leading-relaxed mb-16 text-center max-w-2xl mx-auto">
          We leverage blockchain datasets and machine learning algorithms to assess threats across DeFi smart contracts and transactions.
        </p>

        <div className="grid md:grid-cols-2 gap-8">
          <div className="glass-panel p-6 rounded-xl border border-cyber-border">
            <Zap className="h-8 w-8 text-cyber-cyan mb-4" />
            <h3 className="font-display font-bold text-lg text-white mb-2">Instant Token Audits</h3>
            <p className="text-slate-400 text-sm leading-relaxed mb-4">
              Enter any smart contract address. AegisShield pulls parameters directly from the blockchain:
            </p>
            <ul className="space-y-2 text-xs text-slate-300">
              <li className="flex items-center gap-2"><CheckCircle className="h-3 w-3 text-cyber-cyan" /> Locked Liquidity Percentage</li>
              <li className="flex items-center gap-2"><CheckCircle className="h-3 w-3 text-cyber-cyan" /> Top Holders Wallet Accumulation</li>
              <li className="flex items-center gap-2"><CheckCircle className="h-3 w-3 text-cyber-cyan" /> Developer Balances & Creator Powers</li>
              <li className="flex items-center gap-2"><CheckCircle className="h-3 w-3 text-cyber-cyan" /> Etherscan Source Code Verification status</li>
            </ul>
          </div>

          <div className="glass-panel p-6 rounded-xl border border-cyber-border">
            <BarChart3 className="h-8 w-8 text-cyber-purple mb-4" />
            <h3 className="font-display font-bold text-lg text-white mb-2">Predictive ML Risk Scoring</h3>
            <p className="text-slate-400 text-sm leading-relaxed mb-4">
              Our backend matches variables against a trained model to predict fraud:
            </p>
            <ul className="space-y-2 text-xs text-slate-300">
              <li className="flex items-center gap-2"><CheckCircle className="h-3 w-3 text-cyber-purple" /> Trained on 10,000+ labeled token datasets</li>
              <li className="flex items-center gap-2"><CheckCircle className="h-3 w-3 text-cyber-purple" /> Model comparison (XGBoost, Random Forest, Logistic Regression)</li>
              <li className="flex items-center gap-2"><CheckCircle className="h-3 w-3 text-cyber-purple" /> Protection against honeypots, mint functions, and liquidity drains</li>
            </ul>
          </div>

          <div className="glass-panel p-6 rounded-xl border border-cyber-border">
            <Database className="h-8 w-8 text-cyber-green mb-4" />
            <h3 className="font-display font-bold text-lg text-white mb-2">Wallet Behavioral Auditor</h3>
            <p className="text-slate-400 text-sm leading-relaxed mb-4">
              Evaluates suspicious address patterns to detect laundering, mixing, or dump risks:
            </p>
            <ul className="space-y-2 text-xs text-slate-300">
              <li className="flex items-center gap-2"><CheckCircle className="h-3 w-3 text-cyber-green" /> Wallet age and creation details</li>
              <li className="flex items-center gap-2"><CheckCircle className="h-3 w-3 text-cyber-green" /> High frequency transactions and cyclic transfers</li>
              <li className="flex items-center gap-2"><CheckCircle className="h-3 w-3 text-cyber-green" /> Interactions with blacklisted hacker wallets</li>
            </ul>
          </div>

          <div className="glass-panel p-6 rounded-xl border border-cyber-border">
            <Key className="h-8 w-8 text-cyber-yellow mb-4" />
            <h3 className="font-display font-bold text-lg text-white mb-2">AI Explanation Generation</h3>
            <p className="text-slate-400 text-sm leading-relaxed mb-4">
              Converts complex blockchain metrics into readable English recommendations:
            </p>
            <ul className="space-y-2 text-xs text-slate-300">
              <li className="flex items-center gap-2"><CheckCircle className="h-3 w-3 text-cyber-yellow" /> Plain english reasoning behind the 0-100 score</li>
              <li className="flex items-center gap-2"><CheckCircle className="h-3 w-3 text-cyber-yellow" /> Structured action warnings (Buy, Avoid, Monitor)</li>
              <li className="flex items-center gap-2"><CheckCircle className="h-3 w-3 text-cyber-yellow" /> Printable PDF and CSV audit logs for compliance</li>
            </ul>
          </div>
        </div>
      </main>

      <footer className="border-t border-cyber-border py-8 text-center text-xs text-cyber-text-muted mt-auto">
        <p>&copy; {new Date().getFullYear()} AegisShield. Final Year Engineering Project.</p>
      </footer>
    </div>
  );
};

export default Features;
