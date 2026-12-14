import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Shield, Eye, EyeOff, Loader2, AlertCircle, CheckCircle } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { api, getApiErrorMessage } from '../services/api';

const Register: React.FC = () => {
  const { login } = useAuth();
  const navigate = useNavigate();

  const [fullName, setFullName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setIsLoading(true);

    const credentials = { email: email.trim(), password };

    try {
      // 1. Post to register
      const registration = await api.post<{ id: string }>('/auth/register', {
        ...credentials,
        full_name: fullName.trim() || null,
      });
      if (registration.status !== 201 || !registration.data?.id) {
        setError('The server did not return a registration result. Check the API connection and try again.');
        return;
      }

      setSuccess(true);

      // 2. Auto login
      try {
        const loginResp = await api.post<{ access_token: string }>('/auth/login/json', credentials);
        if (!loginResp.data?.access_token) throw new Error('Missing session token');
        await login(loginResp.data.access_token);
        navigate('/dashboard', { replace: true });
      } catch {
        setError('Automatic sign-in failed. Use Login to sign in with the account you just created.');
      }
    } catch (err) {
      setError(getApiErrorMessage(err, 'Account creation failed. Please try again.'));
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-cyber-bg text-slate-100 flex flex-col justify-center items-center font-sans px-4">
      {/* Background Glow */}
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-80 h-80 bg-cyber-purple/5 rounded-full blur-3xl -z-10 pointer-events-none" />

      {/* Register Card */}
      <div className="w-full max-w-md bg-cyber-card/75 border border-cyber-border rounded-xl p-8 glass-panel shadow-2xl relative">
        
        {/* Logo Header */}
        <div className="flex flex-col items-center mb-8">
          <Link to="/" className="flex items-center gap-2 mb-2">
            <Shield className="h-8 w-8 text-cyber-purple filter drop-shadow-[0_0_8px_rgba(168,85,247,0.4)]" />
            <span className="font-display font-bold text-xl tracking-wider text-white">AEGIS<span className="text-cyber-purple">SHIELD</span></span>
          </Link>
          <p className="text-slate-400 text-xs">Create an account to begin blockchain risk audits.</p>
        </div>

        {error && (
          <div role="alert" className="mb-6 bg-cyber-red/10 border border-cyber-red/40 rounded-lg p-3 text-xs text-cyber-red flex items-center gap-2">
            <AlertCircle className="h-4 w-4 shrink-0" />
            {error}
          </div>
        )}

        {success && (
          <div className="mb-6 bg-cyber-green/10 border border-cyber-green/40 rounded-lg p-3 text-xs text-cyber-green flex items-center gap-2">
            <CheckCircle className="h-4 w-4 shrink-0" />
            Account created successfully.
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-5">
          <div>
            <label className="block text-xs font-semibold uppercase tracking-wider text-slate-400 mb-1.5">
              Full Name
            </label>
            <input
              type="text"
              value={fullName}
              onChange={(e) => setFullName(e.target.value)}
              placeholder="Alex Mercer"
              className="w-full bg-cyber-bg border border-cyber-border rounded-lg px-4 py-2.5 text-sm text-white focus:outline-none focus:border-cyber-purple transition-colors"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold uppercase tracking-wider text-slate-400 mb-1.5">
              Email Address
            </label>
            <input
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="alex@company.com"
              className="w-full bg-cyber-bg border border-cyber-border rounded-lg px-4 py-2.5 text-sm text-white focus:outline-none focus:border-cyber-purple transition-colors"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold uppercase tracking-wider text-slate-400 mb-1.5">
              Password
            </label>
            <div className="relative">
              <input
                type={showPassword ? 'text' : 'password'}
                required
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="At least 6 characters"
                minLength={6}
                className="w-full bg-cyber-bg border border-cyber-border rounded-lg pl-4 pr-10 py-2.5 text-sm text-white focus:outline-none focus:border-cyber-purple transition-colors"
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
            disabled={isLoading || success}
            className="w-full bg-cyber-purple hover:bg-purple-500 text-white font-bold py-2.5 rounded-lg text-sm flex items-center justify-center gap-2 transition-all shadow-cyber-glow-purple disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {isLoading ? (
              <>
                <Loader2 className="h-4 w-4 animate-spin" />
                Registering account...
              </>
            ) : (
              'Create Account'
            )}
          </button>
        </form>

        <div className="mt-8 text-center text-xs text-slate-400">
          Already have an account?{' '}
          <Link to="/login" className="text-cyber-purple font-semibold hover:underline">
            Login
          </Link>
        </div>
      </div>
    </div>
  );
};

export default Register;
