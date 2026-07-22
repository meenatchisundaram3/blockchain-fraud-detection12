import React, { useState } from 'react';
import { Link, useNavigate, useLocation } from 'react-router-dom';
import { 
  Shield, 
  LayoutDashboard, 
  Cpu, 
  Wallet, 
  FileText, 
  Settings as SettingsIcon, 
  User as UserIcon, 
  LogOut, 
  Menu, 
  X, 
  Bell, 
  Lock 
} from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import GlobalSearch from './GlobalSearch';

interface DashboardLayoutProps {
  children: React.ReactNode;
}

const DashboardLayout: React.FC<DashboardLayoutProps> = ({ children }) => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const [mobileOpen, setMobileOpen] = useState(false);
  const [showNotifications, setShowNotifications] = useState(false);

  const menuItems = [
    { name: 'Dashboard', path: '/dashboard', icon: LayoutDashboard },
    { name: 'Token Analyzer', path: '/token-analyzer', icon: Cpu },
    { name: 'Wallet Analyzer', path: '/wallet-analyzer', icon: Wallet },
    { name: 'Reports History', path: '/reports', icon: FileText },
    { name: 'My Profile', path: '/profile', icon: UserIcon },
    { name: 'System Settings', path: '/settings', icon: SettingsIcon },
  ];

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  const isActive = (path: string) => location.pathname === path;

  return (
    <div className="min-h-screen bg-cyber-bg text-slate-100 flex flex-col md:flex-row font-sans">
      {/* Sidebar - Desktop */}
      <aside className="hidden md:flex flex-col w-64 bg-cyber-card border-r border-cyber-border p-6 shrink-0 z-30">
        {/* Brand Logo */}
        <div className="flex items-center gap-2 mb-10">
          <Shield className="h-6 w-6 text-cyber-cyan" />
          <span className="font-display font-bold tracking-wider text-white">AEGIS<span className="text-cyber-cyan">SHIELD</span></span>
        </div>

        {/* Navigation Menu */}
        <nav className="flex-1 space-y-2">
          {menuItems.map((item) => {
            const Icon = item.icon;
            return (
              <Link
                key={item.name}
                to={item.path}
                className={`flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-semibold transition-all ${
                  isActive(item.path)
                    ? 'bg-cyber-accent text-white shadow-cyber-glow-purple'
                    : 'text-slate-400 hover:bg-cyber-card-light hover:text-white'
                }`}
              >
                <Icon className="h-4 w-4" />
                {item.name}
              </Link>
            );
          })}

          {/* Admin panel link */}
          {user?.role === 'admin' && (
            <Link
              to="/admin"
              className={`flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-semibold transition-all border border-dashed border-cyber-purple/30 ${
                isActive('/admin')
                  ? 'bg-cyber-purple text-white shadow-cyber-glow-purple'
                  : 'text-cyber-purple hover:bg-cyber-purple/10'
              }`}
            >
              <Lock className="h-4 w-4" />
              Admin Control
            </Link>
          )}
        </nav>

        {/* User Card & Logout */}
        <div className="border-t border-cyber-border pt-6 mt-6">
          <div className="flex items-center gap-3 mb-4">
            <div className="h-9 w-9 rounded-full bg-cyber-card-light flex items-center justify-center border border-cyber-border text-sm font-bold text-cyber-cyan">
              {user?.full_name?.charAt(0).toUpperCase() || 'U'}
            </div>
            <div className="overflow-hidden">
              <p className="text-sm font-bold text-white truncate">{user?.full_name || 'Aegis Auditor'}</p>
              <p className="text-xs text-slate-400 capitalize truncate">{user?.role}</p>
            </div>
          </div>
          <button
            onClick={handleLogout}
            className="w-full flex items-center gap-3 px-4 py-2.5 rounded-lg text-sm font-semibold text-cyber-red hover:bg-cyber-red/10 transition-colors"
          >
            <LogOut className="h-4 w-4" />
            Sign Out
          </button>
        </div>
      </aside>

      {/* Sidebar - Mobile Navigation Drawer */}
      {mobileOpen && (
        <div className="md:hidden fixed inset-0 bg-black/60 backdrop-blur-sm z-40 transition-opacity">
          <aside className="w-64 max-w-[80vw] h-full bg-cyber-card border-r border-cyber-border p-6 flex flex-col">
            <div className="flex justify-between items-center mb-10">
              <div className="flex items-center gap-2">
                <Shield className="h-6 w-6 text-cyber-cyan" />
                <span className="font-display font-bold tracking-wider text-white">AEGIS<span className="text-cyber-cyan">SHIELD</span></span>
              </div>
              <button onClick={() => setMobileOpen(false)} className="text-slate-400 hover:text-white">
                <X className="h-5 w-5" />
              </button>
            </div>

            <nav className="flex-1 space-y-2">
              {menuItems.map((item) => {
                const Icon = item.icon;
                return (
                  <Link
                    key={item.name}
                    to={item.path}
                    onClick={() => setMobileOpen(false)}
                    className={`flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-semibold transition-all ${
                      isActive(item.path)
                        ? 'bg-cyber-accent text-white shadow-cyber-glow-purple'
                        : 'text-slate-400 hover:bg-cyber-card-light hover:text-white'
                    }`}
                  >
                    <Icon className="h-4 w-4" />
                    {item.name}
                  </Link>
                );
              })}

              {user?.role === 'admin' && (
                <Link
                  to="/admin"
                  onClick={() => setMobileOpen(false)}
                  className={`flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-semibold transition-all border border-dashed border-cyber-purple/30 ${
                    isActive('/admin')
                      ? 'bg-cyber-purple text-white shadow-cyber-glow-purple'
                      : 'text-cyber-purple hover:bg-cyber-purple/10'
                  }`}
                >
                  <Lock className="h-4 w-4" />
                  Admin Control
                </Link>
              )}
            </nav>

            <div className="border-t border-cyber-border pt-6 mt-6">
              <button
                onClick={handleLogout}
                className="w-full flex items-center gap-3 px-4 py-2.5 rounded-lg text-sm font-semibold text-cyber-red hover:bg-cyber-red/10 transition-colors"
              >
                <LogOut className="h-4 w-4" />
                Sign Out
              </button>
            </div>
          </aside>
        </div>
      )}

      {/* Main Content Area */}
      <div className="flex-1 flex flex-col overflow-x-hidden min-h-screen">
        {/* Header bar */}
        <header className="h-16 border-b border-cyber-border px-6 flex justify-between items-center bg-cyber-card/30 glass-panel sticky top-0 z-20">
          <div className="flex items-center gap-4 flex-1 mr-6">
            <button
              onClick={() => setMobileOpen(true)}
              className="md:hidden text-slate-400 hover:text-white focus:outline-none shrink-0"
            >
              <Menu className="h-6 w-6" />
            </button>
            <div className="hidden md:block flex-1">
              <GlobalSearch />
            </div>
          </div>

          <div className="flex items-center gap-4 relative">
            {/* Notification Indicator Button */}
            <button 
              onClick={() => setShowNotifications(!showNotifications)}
              className="relative p-2 rounded-lg bg-cyber-card border border-cyber-border text-slate-400 hover:text-white transition-colors"
            >
              <Bell className="h-4 w-4" />
              <span className="absolute top-1 right-1 h-1.5 w-1.5 bg-cyber-cyan rounded-full animate-pulse" />
            </button>

            {showNotifications && (
              <div className="absolute right-0 top-11 w-80 bg-cyber-card border border-cyber-border rounded-lg shadow-xl p-4 glass-panel z-50 text-left">
                <h4 className="text-sm font-display font-bold text-white mb-3">Recent Security Alerts</h4>
                <div className="space-y-3 text-xs">
                  <div className="border-b border-cyber-border pb-2">
                    <p className="font-semibold text-cyber-cyan">System Seeding Completed</p>
                    <p className="text-slate-400 mt-0.5">Admin user and default configurations seeded successfully.</p>
                  </div>
                  <div>
                    <p className="font-semibold text-cyber-yellow">Scan Credits Synchronized</p>
                    <p className="text-slate-400 mt-0.5">Your scanning credit balance is active.</p>
                  </div>
                </div>
              </div>
            )}

            <div className="flex items-center gap-2 pl-2 border-l border-cyber-border">
              <span className="text-xs text-slate-400 hidden sm:inline">{user?.email}</span>
            </div>
          </div>
        </header>

        {/* Dynamic Page Content Wrapper */}
        <main className="flex-1 p-6 md:p-10 max-w-7xl mx-auto w-full flex flex-col">
          {children}
        </main>
      </div>
    </div>
  );
};

export default DashboardLayout;
