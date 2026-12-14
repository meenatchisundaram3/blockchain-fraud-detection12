import React, { useState } from 'react';
import { Link, useNavigate, useSearchParams } from 'react-router-dom';
import { Shield, Eye, EyeOff, Loader2, AlertCircle } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { api, getApiErrorMessage } from '../services/api';

const Login: React.FC = () => {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const sessionExpired = searchParams.get('expired') === 'true';

  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setIsLoading(true);

    try {
      const response = await api.post<{ access_token: string }>('/auth/login/json', {
        email,
        password,
      });
      if (!response.data?.access_token) {
        setError('The server did not return a sign-in result. Check the API connection and try again.');
        return;
      }
      await login(response.data.access_token);
      navigate('/dashboard');
    } catch (err) {
      setError(getApiErrorMessage(err, 'Sign-in could not be completed. Check the API connection and try again.'));
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-cyber-bg text-slate-100 flex flex-col justify-center items-center font-sans px-4">
      {/* Background Glow */}
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-80 h-80 bg-cyber-accent/5 rounded-full blur-3xl -z-10 pointer-events-none" />

      {/* Login Card */}
      <div className="w-full max-w-md bg-cyber-card/75 border border-cyber-border rounded-xl p-8 glass-panel shadow-2xl relative">
        
        {/* Logo Header */}
        <div className="flex flex-col items-center mb-8">
          <Link to="/" className="flex items-center gap-2 mb-2">
            <Shield className="h-8 w-8 text-cyber-cyan filter drop-shadow-[0_0_8px_rgba(6,182,212,0.4)]" />
            <span className="font-display font-bold text-xl tracking-wider text-white">AEGIS<span className="text-cyber-cyan">SHIELD</span></span>
          </Link>
          <p className="text-slate-400 text-xs">Verify smart contract risk profiles and wallet behavior.</p>
        </div>

        {sessionExpired && (
          <div className="mb-6 bg-cyber-yellow/10 border border-cyber-yellow/40 rounded-lg p-3 text-xs text-cyber-yellow flex items-center gap-2">
            <AlertCircle className="h-4 w-4 shrink-0" />
            Your session has expired. Please log in again to continue.
          </div>
        )}

        {error && (
          <div className="mb-6 bg-cyber-red/10 border border-cyber-red/40 rounded-lg p-3 text-xs text-cyber-red flex items-center gap-2">
            <AlertCircle className="h-4 w-4 shrink-0" />
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-5">
          <div>
            <label className="block text-xs font-semibold uppercase tracking-wider text-slate-400 mb-1.5">
              Email Address
            </label>
            <input
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="name@company.com"
              className="w-full bg-cyber-bg border border-cyber-border rounded-lg px-4 py-2.5 text-sm text-white focus:outline-none focus:border-cyber-cyan transition-colors"
            />
          </div>

          <div>
            <div className="flex justify-between items-center mb-1.5">
              <label className="block text-xs font-semibold uppercase tracking-wider text-slate-400">
                Password
              </label>
              <span className="text-xs text-slate-400">Forgot password? Contact your administrator.</span>
            </div>
            <div className="relative">
              <input
                type={showPassword ? 'text' : 'password'}
                required
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="••••••••"
                className="w-full bg-cyber-bg border border-cyber-border rounded-lg pl-4 pr-10 py-2.5 text-sm text-white focus:outline-none focus:border-cyber-cyan transition-colors"
              />
              <button
                type="button"
                onClick={() => setShowPassword(!showPassword)}
                className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 hover:text-white"
              >
                {showPassword ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
              </button>
            </div>
          </div>

          <button
            type="submit"
            disabled={isLoading}
            className="w-full bg-cyber-cyan hover:bg-cyan-500 text-black font-bold py-2.5 rounded-lg text-sm flex items-center justify-center gap-2 transition-all shadow-cyber-glow-cyan disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {isLoading ? (
              <>
                <Loader2 className="h-4 w-4 animate-spin" />
                Authenticating...
              </>
            ) : (
              'Access Dashboard'
            )}
          </button>
        </form>

        <div className="mt-8 text-center text-xs text-slate-400">
          Don't have an account?{' '}
          <Link to="/register" className="text-cyber-cyan font-semibold hover:underline">
            Register for Free
          </Link>
        </div>
      </div>
    </div>
  );
};

export default Login;
