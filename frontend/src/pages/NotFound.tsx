import React from 'react';
import { Link } from 'react-router-dom';
import { ShieldAlert, ArrowLeft } from 'lucide-react';

const NotFound: React.FC = () => {
  return (
    <div className="min-h-screen bg-cyber-bg text-slate-100 flex flex-col justify-center items-center font-sans px-6 text-center">
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-96 h-96 bg-cyber-red/5 rounded-full blur-3xl -z-10 pointer-events-none" />

      <ShieldAlert className="h-20 w-20 text-cyber-red filter drop-shadow-[0_0_12px_rgba(239,68,68,0.4)] mb-6 animate-pulse" />
      
      <h1 className="font-display text-7xl font-extrabold text-white mb-2">404</h1>
      <h2 className="font-display text-2xl text-slate-300 mb-6">Threat Detected: Resource Not Found</h2>
      
      <p className="text-slate-400 text-sm max-w-md mb-8 leading-relaxed">
        The route you are trying to access does not exist or has been relocated behind a security wall. Return to safety.
      </p>

      <Link to="/" className="bg-cyber-card border border-cyber-border hover:bg-cyber-card-light text-white px-6 py-3 rounded-lg font-bold text-sm flex items-center gap-2 transition-colors">
        <ArrowLeft className="h-4 w-4 text-cyber-cyan" /> Back to Safety
      </Link>
    </div>
  );
};

export default NotFound;
