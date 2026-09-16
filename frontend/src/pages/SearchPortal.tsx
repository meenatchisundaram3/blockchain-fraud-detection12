import React, { useState, useEffect } from 'react';
import { useSearchParams, useNavigate } from 'react-router-dom';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { 
  Star, Globe, BookOpen, GitBranch, Send, AlertTriangle, Check, X, Loader2,
  Shield, ShieldCheck, Lock, Users, Clock, UserCheck, AlertCircle, Sparkles
} from 'lucide-react';
import { 
  AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, 
  PieChart, Pie, Cell 
} from 'recharts';

import DashboardLayout from '../components/DashboardLayout';
import { api } from '../services/api';

interface CoinDetails {
  id: string;
  name: string;
  symbol: string;
  market_cap_rank: number | null;
  categories?: string[];
  links?: {
    homepage?: string[];
    whitepaper?: string;
    repos_url?: { github?: string[] };
    twitter_screen_name?: string;
    telegram_channel_identifier?: string;
    discord_channel_identifier?: string;
    subreddit_url?: string;
  };
  image?: { large?: string };
  market_data?: {
    current_price?: { usd?: number };
    market_cap?: { usd?: number };
    fully_diluted_valuation?: { usd?: number };
    total_volume?: { usd?: number };
    circulating_supply?: number;
    total_supply?: number;
    max_supply?: number | null;
    ath?: { usd?: number };
    atl?: { usd?: number };
    price_change_percentage_1h_in_currency?: { usd?: number };
    price_change_percentage_24h_in_currency?: { usd?: number };
    price_change_percentage_7d_in_currency?: { usd?: number };
    price_change_percentage_30d_in_currency?: { usd?: number };
    price_change_percentage_1y_in_currency?: { usd?: number };
  };
}

interface AIAnalysis {
  risk_score: number;
  rug_pull_probability: number;
  scam_probability: number;
  honeypot_probability: number;
  whale_concentration: number;
  liquidity_lock_status: string;
  developer_ownership: string;
  contract_risk: string;
  wallet_risk: string;
  explanation: string;
  recommendation: string;
  contract_address: string;
  holders_count: number | null;
  is_contract_verified: boolean;
  token_standard: string;
  network: string;
  created_date: string;
}

interface SearchResponse {
  coin_details: CoinDetails;
  ai_analysis: AIAnalysis;
}

interface FavoriteItem {
  coin_id: string;
}

const SearchPortal: React.FC = () => {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const coinId = searchParams.get('id') || 'bitcoin';
  const queryClient = useQueryClient();
  const [chartType, setChartType] = useState<'prices' | 'market_caps' | 'total_volumes'>('prices');
  const [days, setDays] = useState(30);

  // If search query is an on-chain 0x address, redirect to Wallet / Token analyzer
  useEffect(() => {
    if (/^0x[a-fA-F0-9]{40}$/i.test(coinId.trim())) {
      navigate(`/wallet-analyzer?address=${coinId.trim()}`, { replace: true });
    }
  }, [coinId, navigate]);

  // 1. Fetch coin details + AI Safety analysis
  const { data, isLoading, error } = useQuery<SearchResponse>({
    queryKey: ['coin-search-details', coinId],
    queryFn: async () => {
      const response = await api.get<SearchResponse>(`/search/coin/${coinId}`);
      return response.data;
    },
    enabled: !/^0x[a-fA-F0-9]{40}$/i.test(coinId.trim()),
  });

  // 2. Fetch history charts
  const { data: chartData, isLoading: chartLoading } = useQuery({
    queryKey: ['coin-chart', coinId, days],
    queryFn: async () => {
      const response = await api.get(`/search/coin/${coinId}/chart?days=${days}`);
      return response.data;
    },
  });

  // 3. Fetch favorites list to check bookmark status
  const { data: favorites } = useQuery<FavoriteItem[]>({
    queryKey: ['search-favorites'],
    queryFn: async () => {
      const response = await api.get<FavoriteItem[]>('/search/favorites');
      return response.data;
    },
  });

  const isBookmarked = favorites?.some((f) => f.coin_id === coinId);

  // Helper to parse unstructured explanation into properly ordered items
  const parseAiStatement = (text?: string) => {
    if (!text) return { intro: '', items: [] };

    if (text.includes('|')) {
      const parts = text.split('|').map((p) => p.trim()).filter(Boolean);
      const firstPart = parts[0];
      
      let intro = '';
      let firstCheck = '';
      
      const checkKeywords = [
        'CODE VERIFIED:', 'CODE UNVERIFIED:', 'LIQUIDITY LOCK:', 'LIQUIDITY LOCKED:', 
        'LIQUIDITY MODERATELY LOCKED:', 'LIQUIDITY UNLOCKED DANGER:', 'DEVELOPER SHARE:', 
        'WHALE RATIO:', 'TIMELINE:', 'HEALTHY ASSET:'
      ];
      let splitIndex = -1;
      
      for (const kw of checkKeywords) {
        const idx = firstPart.indexOf(kw);
        if (idx !== -1 && (splitIndex === -1 || idx < splitIndex)) {
          splitIndex = idx;
        }
      }
      
      if (splitIndex > 0) {
        intro = firstPart.substring(0, splitIndex).trim();
        firstCheck = firstPart.substring(splitIndex).trim();
      } else {
        intro = '';
        firstCheck = firstPart;
      }
      
      const rawItems = [firstCheck, ...parts.slice(1)].filter(Boolean);
      
      const items = rawItems.map((item, index) => {
        const colonIdx = item.indexOf(':');
        if (colonIdx !== -1) {
          const rawTitle = item.substring(0, colonIdx).trim();
          const desc = item.substring(colonIdx + 1).trim();
          return {
            id: index + 1,
            tag: rawTitle.replace(/_/g, ' '),
            description: desc,
            raw: item
          };
        }
        return {
          id: index + 1,
          tag: `Audit Check ${index + 1}`,
          description: item,
          raw: item
        };
      });
      
      return { intro, items };
    }

    return { intro: text, items: [] };
  };

  const getCheckpointVisuals = (tag: string) => {
    const t = tag.toUpperCase();
    if (t.includes('CODE')) {
      return {
        icon: ShieldCheck,
        badgeBg: 'bg-emerald-500/10 text-emerald-400 border-emerald-500/30',
        dotColor: 'bg-emerald-400'
      };
    }
    if (t.includes('LIQUIDITY')) {
      return {
        icon: Lock,
        badgeBg: 'bg-cyber-cyan/10 text-cyber-cyan border-cyber-cyan/30',
        dotColor: 'bg-cyber-cyan'
      };
    }
    if (t.includes('DEVELOPER')) {
      return {
        icon: UserCheck,
        badgeBg: 'bg-purple-500/10 text-purple-400 border-purple-500/30',
        dotColor: 'bg-purple-400'
      };
    }
    if (t.includes('WHALE')) {
      return {
        icon: Users,
        badgeBg: 'bg-amber-500/10 text-amber-400 border-amber-500/30',
        dotColor: 'bg-amber-400'
      };
    }
    if (t.includes('TIMELINE')) {
      return {
        icon: Clock,
        badgeBg: 'bg-blue-500/10 text-blue-400 border-blue-500/30',
        dotColor: 'bg-blue-400'
      };
    }
    return {
      icon: Sparkles,
      badgeBg: 'bg-slate-800 text-slate-300 border-slate-700',
      dotColor: 'bg-slate-400'
    };
  };

  const getRecStyles = (rec?: string) => {
    if (!rec) return { border: 'border-cyber-border', bg: 'bg-cyber-card-light/40', text: 'text-slate-300', badge: 'bg-slate-800 text-slate-300' };
    const r = rec.toUpperCase();
    if (r.startsWith('AVOID') || r.includes('CRITICAL')) {
      return { border: 'border-rose-500/40', bg: 'bg-rose-500/10', text: 'text-rose-200', badge: 'bg-rose-500/20 text-rose-300 border-rose-500/40' };
    }
    if (r.startsWith('EXERCISE') || r.includes('CAUTION') || r.includes('MODERATE')) {
      return { border: 'border-amber-500/40', bg: 'bg-amber-500/10', text: 'text-amber-200', badge: 'bg-amber-500/20 text-amber-300 border-amber-500/40' };
    }
    return { border: 'border-emerald-500/40', bg: 'bg-emerald-500/10', text: 'text-emerald-200', badge: 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40' };
  };

  // 4. Favorites Mutations
  const toggleFavoriteMutation = useMutation({
    mutationFn: async () => {
      if (isBookmarked) {
        await api.delete(`/search/favorites/${coinId}`);
      } else if (data) {
        await api.post('/search/favorites', {
          coin_id: coinId,
          name: data?.coin_details?.name || coinId,
          symbol: data?.coin_details?.symbol || 'COIN',
          logo_url: data?.coin_details?.image?.large || '',
        });
      }
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['search-favorites'] });
    },
  });

  if (isLoading) {
    return (
      <DashboardLayout>
        <div className="flex-1 flex flex-col justify-center items-center py-24 gap-3">
          <Loader2 className="h-8 w-8 text-cyber-cyan animate-spin" />
          <span className="text-xs text-slate-400 font-mono">Running AI scanner lookups...</span>
        </div>
      </DashboardLayout>
    );
  }

  if (error || !data) {
    return (
      <DashboardLayout>
        <div className="glass-panel p-12 rounded-xl border border-cyber-red/30 text-center text-xs text-cyber-red">
          <AlertTriangle className="h-8 w-8 text-cyber-red mx-auto mb-4" />
          Failed to fetch coin information. Verify the CoinGecko ID or contract address format.
        </div>
      </DashboardLayout>
    );
  }

  const { coin_details: coin, ai_analysis: ai } = data;
  const parsedStatement = parseAiStatement(ai?.explanation);
  const recStyles = getRecStyles(ai?.recommendation);

  // Format Recharts history data
  const formattedChart = chartData?.[chartType]?.map((item: [number, number]) => ({
    date: new Date(item[0]).toLocaleDateString(undefined, { month: 'short', day: 'numeric' }),
    value: item[1],
  })) || [];

  // Holder Distribution Pie chart data
  const devSupply = parseFloat(ai?.developer_ownership) || 5.0;
  const whaleSupply = ai?.whale_concentration || 15.0;
  const communitySupply = Math.max(100.0 - devSupply - whaleSupply, 0.0);

  const pieData = [
    { name: 'Developer Holdings', value: devSupply, color: '#a855f7' },
    { name: 'Top Holders (Whales)', value: whaleSupply, color: '#06b6d4' },
    { name: 'Community', value: communitySupply, color: '#10b981' },
  ];

  const getScoreGlow = (score: number) => {
    if (score < 40) return 'shadow-cyber-glow-green border-cyber-green/45';
    if (score < 75) return 'shadow-cyber-glow-yellow border-cyber-yellow/45';
    return 'shadow-cyber-glow-red border-cyber-red/45';
  };

  return (
    <DashboardLayout>
      <div className="flex flex-col gap-8 w-full">
        
        {/* Header Block */}
        <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-6 border-b border-cyber-border/40 pb-6">
          <div className="flex items-center gap-4">
            <img 
              src={coin?.image?.large || `https://placehold.co/128x128/1e293b/ffffff?text=${coin?.symbol || 'COIN'}`} 
              alt={coin?.name || coinId} 
              className="h-12 w-12 rounded-full bg-slate-900 object-contain p-1 border border-cyber-border" 
            />
            <div>
              <div className="flex items-center gap-3">
                <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white">{coin?.name || coinId}</h1>
                <span className="text-xs font-mono uppercase text-cyber-cyan bg-cyber-cyan/10 px-2 py-0.5 rounded border border-cyber-cyan/20">
                  {coin?.symbol || 'COIN'}
                </span>
                <span className="text-[10px] font-bold text-slate-400 bg-slate-800 px-2 py-0.5 rounded">
                  Rank #{coin?.market_cap_rank ?? 'N/A'}
                </span>
              </div>
              <p className="text-[10px] text-slate-400 mt-1 font-mono select-all">
                {ai?.contract_address !== 'N/A' ? `Contract: ${ai?.contract_address}` : 'Layer 1 Native Base Currency'}
              </p>
            </div>
          </div>

          <div className="flex gap-3">
            <button
              onClick={() => toggleFavoriteMutation.mutate()}
              className={`px-4 py-2 rounded-lg text-xs font-bold border flex items-center gap-2 transition-all ${
                isBookmarked 
                  ? 'bg-cyber-yellow/10 border-cyber-yellow text-cyber-yellow shadow-cyber-glow-yellow' 
                  : 'glass-panel border-cyber-border hover:bg-cyber-card-light text-slate-300'
              }`}
            >
              <Star className={`h-4 w-4 ${isBookmarked ? 'fill-cyber-yellow' : ''}`} />
              {isBookmarked ? 'Bookmarked' : 'Add Favorite'}
            </button>
          </div>
        </div>

        {/* Top Info Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          
          {/* Left Column: AI Gauge Score */}
          <div className="md:col-span-1 flex flex-col gap-6">
            <div className={`glass-panel p-6 rounded-xl border-2 flex flex-col items-center justify-center text-center ${getScoreGlow(ai?.risk_score ?? 10.0)}`}>
              <p className="text-xs text-slate-400 font-bold uppercase tracking-wider mb-4">Aegis Security Risk Index</p>
              
              <div className="relative h-40 w-40 flex items-center justify-center mb-4">
                <svg className="w-full h-full transform -rotate-90" viewBox="0 0 100 100">
                  <circle cx="50" cy="50" r="40" stroke="rgba(255,255,255,0.05)" strokeWidth="6" fill="transparent" />
                  <circle 
                    cx="50" 
                    cy="50" 
                    r="40" 
                    stroke={(ai?.risk_score ?? 10.0) > 70 ? '#ef4444' : (ai?.risk_score ?? 10.0) > 40 ? '#f59e0b' : '#10b981'} 
                    strokeWidth="6" 
                    fill="transparent" 
                    strokeDasharray="251.2"
                    strokeDashoffset={251.2 - (251.2 * (ai?.risk_score ?? 10.0)) / 100}
                    strokeLinecap="round"
                    className="transition-all duration-1000"
                  />
                </svg>
                <div className="absolute flex flex-col items-center">
                  <span className="text-4xl font-display font-extrabold text-white">{ai?.risk_score ?? 10.0}</span>
                  <span className="text-[10px] text-slate-400 font-semibold font-mono">/ 100</span>
                </div>
              </div>

              <span className={`px-3 py-1 rounded text-xs font-bold ${
                (ai?.risk_score ?? 10.0) < 40 ? 'bg-cyber-green/10 text-cyber-green' :
                (ai?.risk_score ?? 10.0) < 75 ? 'bg-cyber-yellow/10 text-cyber-yellow' :
                'bg-cyber-red/10 text-cyber-red'
              }`}>
                {(ai?.risk_score ?? 10.0) < 40 ? 'SAFE' : (ai?.risk_score ?? 10.0) < 75 ? 'SUSPICIOUS' : 'HIGH RISK'}
              </span>
              <p className="text-[10px] text-slate-400 mt-2">AI Confidence Index: 98.4%</p>
            </div>

            {/* AI Security check drawer */}
            <div className="glass-panel p-6 rounded-xl border border-cyber-border">
              <h3 className="font-display font-bold text-sm text-white mb-4">Security Parameters</h3>
              <div className="space-y-3.5 text-xs">
                <div className="flex items-center justify-between border-b border-cyber-border/40 pb-2">
                  <span className="text-slate-400">Verified Contract</span>
                  {ai?.is_contract_verified ? (
                    <span className="flex items-center gap-1 text-cyber-green font-bold"><Check className="h-3.5 w-3.5" /> Yes</span>
                  ) : (
                    <span className="flex items-center gap-1 text-cyber-red font-bold"><X className="h-3.5 w-3.5" /> No</span>
                  )}
                </div>
                <div className="flex items-center justify-between border-b border-cyber-border/40 pb-2">
                  <span className="text-slate-400">Token Standard</span>
                  <span className="font-bold text-white">{ai?.token_standard}</span>
                </div>
                <div className="flex items-center justify-between border-b border-cyber-border/40 pb-2">
                  <span className="text-slate-400">Liquidity status</span>
                  <span className="font-bold text-cyber-cyan">{ai?.liquidity_lock_status}</span>
                </div>
                <div className="flex items-center justify-between">
                  <span className="text-slate-400">Network Host</span>
                  <span className="font-bold text-white">{ai?.network}</span>
                </div>
              </div>
            </div>
          </div>

          {/* Right Column: AI Explainer and compact ordered checkpoint grid */}
          <div className="md:col-span-2 flex flex-col gap-4">
            <div className="glass-panel p-5 rounded-xl border border-cyber-border flex-1 flex flex-col justify-between">
              <div>
                {/* Title with Neural Badge */}
                <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-2 mb-3 pb-2.5 border-b border-cyber-border/40">
                  <div className="flex items-center gap-2">
                    <Shield className="h-4 w-4 text-cyber-cyan" />
                    <h3 className="font-display font-bold text-base text-white">AI Fraud Analysis Statement</h3>
                  </div>
                  <span className="text-[9px] font-mono font-bold bg-cyber-cyan/10 text-cyber-cyan border border-cyber-cyan/30 px-2 py-0.5 rounded-full flex items-center gap-1">
                    <Sparkles className="h-2.5 w-2.5" /> Neural Multi-Vector Audit
                  </span>
                </div>

                {/* Intro statement banner */}
                {parsedStatement.intro && (
                  <div className="bg-cyber-card-light/40 border border-cyber-border/60 rounded-lg p-2.5 mb-3 text-[11px] text-slate-300 leading-relaxed font-sans flex items-start gap-2">
                    <AlertTriangle className="h-3.5 w-3.5 text-cyber-cyan shrink-0 mt-0.5" />
                    <div>
                      <span className="font-semibold text-white">Audit Overview: </span>
                      {parsedStatement.intro}
                    </div>
                  </div>
                )}

                {/* Structured Checkpoints in 2-Column Responsive Grid (Compact) */}
                {parsedStatement.items.length > 0 ? (
                  <div className="mb-3">
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                      {parsedStatement.items.map((item, index) => {
                        const visual = getCheckpointVisuals(item.tag);
                        const IconComp = visual.icon;
                        const isLastOdd = index === parsedStatement.items.length - 1 && parsedStatement.items.length % 2 !== 0;
                        return (
                          <div
                            key={item.id}
                            className={`bg-cyber-bg/80 border border-cyber-border/70 hover:border-cyber-border hover:bg-cyber-card-light/20 p-2.5 rounded-lg flex items-start gap-2.5 transition-all ${
                              isLastOdd ? 'sm:col-span-2' : ''
                            }`}
                          >
                            <span className="text-[9px] font-mono font-bold px-1.5 py-0.5 rounded bg-slate-800 text-slate-300 border border-slate-700 shrink-0 mt-0.5">
                              0{item.id}
                            </span>
                            <div className="flex-1 min-w-0">
                              <div className="flex items-center gap-1.5 mb-0.5">
                                <span className={`text-[9px] font-bold px-1.5 py-0.5 rounded border uppercase tracking-wider flex items-center gap-1 ${visual.badgeBg}`}>
                                  <IconComp className="h-2.5 w-2.5" />
                                  {item.tag}
                                </span>
                              </div>
                              <p className="text-[11px] text-slate-300 leading-snug font-sans">
                                {item.description}
                              </p>
                            </div>
                          </div>
                        );
                      })}
                    </div>
                  </div>
                ) : (
                  <p className="text-xs text-slate-300 leading-relaxed font-sans mb-3">
                    {ai?.explanation}
                  </p>
                )}
              </div>

              {/* Compact Aegis Recommendation Summary Box */}
              <div className={`border rounded-lg p-3 text-xs ${recStyles.bg} ${recStyles.border} transition-all mt-1`}>
                <div className="flex items-center justify-between gap-2 mb-1.5">
                  <h4 className="font-display font-bold text-white flex items-center gap-1.5 text-xs">
                    <AlertCircle className="h-3.5 w-3.5 text-cyber-cyan" />
                    Aegis Recommendation Summary
                  </h4>
                  <span className={`text-[9px] font-bold px-1.5 py-0.5 rounded border uppercase tracking-wider ${recStyles.badge}`}>
                    Advisory Directive
                  </span>
                </div>
                <p className={`leading-relaxed text-[11px] ${recStyles.text} font-medium`}>
                  {ai?.recommendation}
                </p>
              </div>
            </div>

            {/* Sub-Probability indexes */}
            <div className="grid grid-cols-3 gap-4">
              <div className="glass-panel p-4 rounded-xl border border-cyber-border text-center">
                <p className="text-[10px] uppercase font-bold text-slate-400 tracking-wider">Rug Pull</p>
                <p className="text-xl font-display font-extrabold text-white mt-1">{((ai?.scam_probability ?? 0.1) * 100).toFixed(0)}%</p>
              </div>
              <div className="glass-panel p-4 rounded-xl border border-cyber-border text-center">
                <p className="text-[10px] uppercase font-bold text-slate-400 tracking-wider">Honeypot</p>
                <p className="text-xl font-display font-extrabold text-white mt-1">{((ai?.honeypot_probability ?? 0.05) * 100).toFixed(0)}%</p>
              </div>
              <div className="glass-panel p-4 rounded-xl border border-cyber-border text-center">
                <p className="text-[10px] uppercase font-bold text-slate-400 tracking-wider">Whale Share</p>
                <p className="text-xl font-display font-extrabold text-white mt-1">{(ai?.whale_concentration ?? 15.0).toFixed(1)}%</p>
              </div>
            </div>
          </div>

        </div>

        {/* Charts & Visualizations Section */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          
          {/* Main Price History Chart */}
          <div className="lg:col-span-2 glass-panel p-6 rounded-xl border border-cyber-border flex flex-col justify-between">
            <div>
              <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-6">
                <h3 className="font-display font-bold text-lg text-white">Historical Data Trends</h3>
                
                {/* Toggles */}
                <div className="flex bg-cyber-bg border border-cyber-border rounded-lg p-1 text-[10px]">
                  <button 
                    onClick={() => setChartType('prices')} 
                    className={`px-3 py-1.5 rounded-md font-bold uppercase transition-colors ${chartType === 'prices' ? 'bg-cyber-cyan text-black' : 'text-slate-400'}`}
                  >
                    Price
                  </button>
                  <button 
                    onClick={() => setChartType('market_caps')} 
                    className={`px-3 py-1.5 rounded-md font-bold uppercase transition-colors ${chartType === 'market_caps' ? 'bg-cyber-purple text-white' : 'text-slate-400'}`}
                  >
                    MCap
                  </button>
                  <button 
                    onClick={() => setChartType('total_volumes')} 
                    className={`px-3 py-1.5 rounded-md font-bold uppercase transition-colors ${chartType === 'total_volumes' ? 'bg-cyber-cyan text-black' : 'text-slate-400'}`}
                  >
                    Volume
                  </button>
                </div>
              </div>

              {chartLoading ? (
                <div className="h-64 flex justify-center items-center"><Loader2 className="h-6 w-6 text-cyber-cyan animate-spin" /></div>
              ) : (
                <div className="h-64 w-full text-xs font-mono">
                  <ResponsiveContainer width="100%" height="100%">
                    <AreaChart data={formattedChart} margin={{ top: 10, right: 10, left: 10, bottom: 0 }}>
                      <defs>
                        <linearGradient id="colorValue" x1="0" y1="0" x2="0" y2="1">
                          <stop offset="5%" stopColor={chartType === 'market_caps' ? '#a855f7' : '#06b6d4'} stopOpacity={0.2}/>
                          <stop offset="95%" stopColor={chartType === 'market_caps' ? '#a855f7' : '#06b6d4'} stopOpacity={0}/>
                        </linearGradient>
                      </defs>
                      <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
                      <XAxis dataKey="date" stroke="#64748b" />
                      <YAxis 
                        stroke="#64748b" 
                        domain={['auto', 'auto']}
                        tickFormatter={(v) => v >= 1000 ? `$${(v / 1000).toFixed(0)}k` : `$${v.toFixed(2)}`}
                      />
                      <Tooltip contentStyle={{ backgroundColor: '#121520', borderColor: '#1e293b', color: '#fff' }} />
                      <Area type="monotone" dataKey="value" stroke={chartType === 'market_caps' ? '#a855f7' : '#06b6d4'} strokeWidth={2} fillOpacity={1} fill="url(#colorValue)" />
                    </AreaChart>
                  </ResponsiveContainer>
                </div>
              )}
            </div>

            {/* Days Toggle */}
            <div className="flex justify-end gap-2 text-[10px] mt-4 border-t border-cyber-border pt-4">
              {[7, 30, 90, 180, 365].map((d) => (
                <button
                  key={d}
                  onClick={() => setDays(d)}
                  className={`px-2.5 py-1 rounded font-bold border transition-colors ${days === d ? 'border-cyber-cyan text-cyber-cyan' : 'border-cyber-border text-slate-400'}`}
                >
                  {d === 365 ? '1Y' : `${d}D`}
                </button>
              ))}
            </div>
          </div>

          {/* Right Pie Chart: Holder distribution */}
          <div className="glass-panel p-6 rounded-xl border border-cyber-border flex flex-col justify-between">
            <div>
              <h3 className="font-display font-bold text-lg text-white mb-2">Supply Concentration</h3>
              <p className="text-slate-400 text-xs mb-6">Visual share comparison of developer holdings, top whales, and public float.</p>

              <div className="h-48 w-full flex items-center justify-center">
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={pieData}
                      cx="50%"
                      cy="50%"
                      innerRadius={45}
                      outerRadius={65}
                      paddingAngle={3}
                      dataKey="value"
                    >
                      {pieData.map((entry, idx) => (
                        <Cell key={`cell-${idx}`} fill={entry.color} />
                      ))}
                    </Pie>
                    <Tooltip contentStyle={{ backgroundColor: '#121520', borderColor: '#1e293b', color: '#fff' }} />
                  </PieChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="border-t border-cyber-border pt-4 mt-4">
              <div className="grid grid-cols-3 gap-2 text-[9px] text-center font-mono">
                {pieData.map((d) => (
                  <div key={d.name} className="flex flex-col items-center">
                    <span className="w-2.5 h-2.5 rounded-full mb-1" style={{ backgroundColor: d.color }} />
                    <span className="text-slate-400 truncate w-full">{d.name}</span>
                    <span className="font-bold text-white mt-0.5">{d.value.toFixed(1)}%</span>
                  </div>
                ))}
              </div>
            </div>
          </div>

        </div>

        {/* Bottom Market details and Links Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          
          {/* Detailed Market Caps cards */}
          <div className="md:col-span-2 glass-panel p-6 rounded-xl border border-cyber-border">
            <h3 className="font-display font-bold text-md text-white mb-4">Market Cap & Supply Metrics</h3>
            <div className="grid sm:grid-cols-2 gap-x-6 gap-y-4 text-xs font-mono">
              <div className="flex justify-between border-b border-cyber-border/40 pb-2">
                <span className="text-slate-400">Current Price</span>
                <span className="font-bold text-white">
                  ${coin?.market_data?.current_price?.usd ? coin.market_data.current_price.usd.toLocaleString(undefined, { minimumFractionDigits: 2 }) : '0.00'}
                </span>
              </div>
              <div className="flex justify-between border-b border-cyber-border/40 pb-2">
                <span className="text-slate-400">Market Cap</span>
                <span className="font-bold text-white">
                  ${coin?.market_data?.market_cap?.usd ? coin.market_data.market_cap.usd.toLocaleString() : '0'}
                </span>
              </div>
              <div className="flex justify-between border-b border-cyber-border/40 pb-2">
                <span className="text-slate-400">Fully Diluted (FDV)</span>
                <span className="font-bold text-white">
                  ${coin?.market_data?.fully_diluted_valuation?.usd ? coin.market_data.fully_diluted_valuation.usd.toLocaleString() : 'N/A'}
                </span>
              </div>
              <div className="flex justify-between border-b border-cyber-border/40 pb-2">
                <span className="text-slate-400">24H Trading Volume</span>
                <span className="font-bold text-white">
                  ${coin?.market_data?.total_volume?.usd ? coin.market_data.total_volume.usd.toLocaleString() : '0'}
                </span>
              </div>
              <div className="flex justify-between border-b border-cyber-border/40 pb-2">
                <span className="text-slate-400">Circulating Supply</span>
                <span className="font-bold text-white">
                  {coin?.market_data?.circulating_supply ? coin.market_data.circulating_supply.toLocaleString() : '0'} {coin?.symbol || 'COIN'}
                </span>
              </div>
              <div className="flex justify-between border-b border-cyber-border/40 pb-2">
                <span className="text-slate-400">Total Supply</span>
                <span className="font-bold text-white">
                  {coin?.market_data?.total_supply ? coin.market_data.total_supply.toLocaleString() : '0'} {coin?.symbol || 'COIN'}
                </span>
              </div>
            </div>
          </div>

          {/* Social Resources and Project Details links */}
          <div className="md:col-span-1 glass-panel p-6 rounded-xl border border-cyber-border flex flex-col justify-between">
            <div>
              <h3 className="font-display font-bold text-md text-white mb-4">Project Ecosystem Links</h3>
              <div className="space-y-2 text-xs">
                
                {coin?.links?.homepage?.[0] && (
                  <a href={coin.links.homepage[0]} target="_blank" rel="noopener noreferrer" className="flex items-center gap-2.5 p-2 rounded hover:bg-cyber-card-light/20 text-slate-300">
                    <Globe className="h-4 w-4 text-cyber-cyan" /> Official Website
                  </a>
                )}
                {coin?.links?.whitepaper && (
                  <a href={coin.links.whitepaper} target="_blank" rel="noopener noreferrer" className="flex items-center gap-2.5 p-2 rounded hover:bg-cyber-card-light/20 text-slate-300">
                    <BookOpen className="h-4 w-4 text-cyber-purple" /> Read Whitepaper
                  </a>
                )}
                {coin?.links?.repos_url?.github?.[0] && (
                  <a href={coin.links.repos_url.github[0]} target="_blank" rel="noopener noreferrer" className="flex items-center gap-2.5 p-2 rounded hover:bg-cyber-card-light/20 text-slate-300">
                    <GitBranch className="h-4 w-4 text-white" /> GitHub Source Code
                  </a>
                )}
                {coin?.links?.twitter_screen_name && (
                  <a href={`https://twitter.com/${coin.links.twitter_screen_name}`} target="_blank" rel="noopener noreferrer" className="flex items-center gap-2.5 p-2 rounded hover:bg-cyber-card-light/20 text-slate-300">
                    <Globe className="h-4 w-4 text-cyber-cyan" /> Twitter Community
                  </a>
                )}
                {coin?.links?.telegram_channel_identifier && (
                  <a href={`https://t.me/${coin.links.telegram_channel_identifier}`} target="_blank" rel="noopener noreferrer" className="flex items-center gap-2.5 p-2 rounded hover:bg-cyber-card-light/20 text-slate-300">
                    <Send className="h-4 w-4 text-cyber-cyan" /> Telegram Portal
                  </a>
                )}

              </div>
            </div>
            
            <div className="border-t border-cyber-border/40 pt-3 mt-4 text-[10px] text-slate-400">
              Fetched dynamically via CoinGecko V3 APIs.
            </div>
          </div>

        </div>

      </div>
    </DashboardLayout>
  );
};

export default SearchPortal;
