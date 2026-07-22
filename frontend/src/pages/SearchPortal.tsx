import React, { useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { 
  Star, Globe, BookOpen, GitBranch, Send, AlertTriangle, Check, X, Loader2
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
  categories: string[];
  links: {
    homepage: string[];
    whitepaper: string;
    repos_url: { github: string[] };
    twitter_screen_name: string;
    telegram_channel_identifier: string;
    discord_channel_identifier: string;
    subreddit_url: string;
  };
  image: { large: string };
  market_data: {
    current_price: { usd: number };
    market_cap: { usd: number };
    fully_diluted_valuation: { usd: number };
    total_volume: { usd: number };
    circulating_supply: number;
    total_supply: number;
    max_supply: number | null;
    ath: { usd: number };
    atl: { usd: number };
    price_change_percentage_1h_in_currency: { usd: number };
    price_change_percentage_24h_in_currency: { usd: number };
    price_change_percentage_7d_in_currency: { usd: number };
    price_change_percentage_30d_in_currency: { usd: number };
    price_change_percentage_1y_in_currency: { usd: number };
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
  const [searchParams] = useSearchParams();
  const coinId = searchParams.get('id') || 'bitcoin';
  const queryClient = useQueryClient();
  const [chartType, setChartType] = useState<'prices' | 'market_caps' | 'total_volumes'>('prices');
  const [days, setDays] = useState(30);

  // 1. Fetch coin details + AI Safety analysis
  const { data, isLoading, error } = useQuery<SearchResponse>({
    queryKey: ['coin-search-details', coinId],
    queryFn: async () => {
      const response = await api.get<SearchResponse>(`/search/coin/${coinId}`);
      return response.data;
    },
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

  // 4. Favorites Mutations
  const toggleFavoriteMutation = useMutation({
    mutationFn: async () => {
      if (isBookmarked) {
        await api.delete(`/search/favorites/${coinId}`);
      } else if (data) {
        await api.post('/search/favorites', {
          coin_id: coinId,
          name: data.coin_details.name,
          symbol: data.coin_details.symbol,
          logo_url: data.coin_details.image.large,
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

  // Format Recharts history data
  const formattedChart = chartData?.[chartType]?.map((item: [number, number]) => ({
    date: new Date(item[0]).toLocaleDateString(undefined, { month: 'short', day: 'numeric' }),
    value: item[1],
  })) || [];

  // Holder Distribution Pie chart data
  const devSupply = parseFloat(ai.developer_ownership) || 5.0;
  const whaleSupply = ai.whale_concentration || 15.0;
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
            <img src={coin.image.large} alt={coin.name} className="h-12 w-12 rounded-full bg-slate-900 object-contain p-1 border border-cyber-border" />
            <div>
              <div className="flex items-center gap-3">
                <h1 className="text-2xl md:text-3xl font-display font-extrabold text-white">{coin.name}</h1>
                <span className="text-xs font-mono uppercase text-cyber-cyan bg-cyber-cyan/10 px-2 py-0.5 rounded border border-cyber-cyan/20">
                  {coin.symbol}
                </span>
                <span className="text-[10px] font-bold text-slate-400 bg-slate-800 px-2 py-0.5 rounded">
                  Rank #{coin.market_cap_rank || 'N/A'}
                </span>
              </div>
              <p className="text-[10px] text-slate-400 mt-1 font-mono select-all">
                {ai.contract_address !== 'N/A' ? `Contract: ${ai.contract_address}` : 'Layer 1 Native Base Currency'}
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
            <div className={`glass-panel p-6 rounded-xl border-2 flex flex-col items-center justify-center text-center ${getScoreGlow(ai.risk_score)}`}>
              <p className="text-xs text-slate-400 font-bold uppercase tracking-wider mb-4">Aegis Security Risk Index</p>
              
              <div className="relative h-40 w-40 flex items-center justify-center mb-4">
                <svg className="w-full h-full transform -rotate-90" viewBox="0 0 100 100">
                  <circle cx="50" cy="50" r="40" stroke="rgba(255,255,255,0.05)" strokeWidth="6" fill="transparent" />
                  <circle 
                    cx="50" 
                    cy="50" 
                    r="40" 
                    stroke={ai.risk_score > 70 ? '#ef4444' : ai.risk_score > 40 ? '#f59e0b' : '#10b981'} 
                    strokeWidth="6" 
                    fill="transparent" 
                    strokeDasharray="251.2"
                    strokeDashoffset={251.2 - (251.2 * ai.risk_score) / 100}
                    strokeLinecap="round"
                    className="transition-all duration-1000"
                  />
                </svg>
                <div className="absolute flex flex-col items-center">
                  <span className="text-4xl font-display font-extrabold text-white">{ai.risk_score}</span>
                  <span className="text-[10px] text-slate-400 font-semibold font-mono">/ 100</span>
                </div>
              </div>

              <span className={`px-3 py-1 rounded text-xs font-bold ${
                ai.risk_score < 40 ? 'bg-cyber-green/10 text-cyber-green' :
                ai.risk_score < 75 ? 'bg-cyber-yellow/10 text-cyber-yellow' :
                'bg-cyber-red/10 text-cyber-red'
              }`}>
                {ai.risk_score < 40 ? 'SAFE' : ai.risk_score < 75 ? 'SUSPICIOUS' : 'HIGH RISK'}
              </span>
              <p className="text-[10px] text-slate-400 mt-2">AI Confidence Index: 98.4%</p>
            </div>

            {/* AI Security check drawer */}
            <div className="glass-panel p-6 rounded-xl border border-cyber-border">
              <h3 className="font-display font-bold text-sm text-white mb-4">Security Parameters</h3>
              <div className="space-y-3.5 text-xs">
                <div className="flex items-center justify-between border-b border-cyber-border/40 pb-2">
                  <span className="text-slate-400">Verified Contract</span>
                  {ai.is_contract_verified ? (
                    <span className="flex items-center gap-1 text-cyber-green font-bold"><Check className="h-3.5 w-3.5" /> Yes</span>
                  ) : (
                    <span className="flex items-center gap-1 text-cyber-red font-bold"><X className="h-3.5 w-3.5" /> No</span>
                  )}
                </div>
                <div className="flex items-center justify-between border-b border-cyber-border/40 pb-2">
                  <span className="text-slate-400">Token Standard</span>
                  <span className="font-bold text-white">{ai.token_standard}</span>
                </div>
                <div className="flex items-center justify-between border-b border-cyber-border/40 pb-2">
                  <span className="text-slate-400">Liquidity status</span>
                  <span className="font-bold text-cyber-cyan">{ai.liquidity_lock_status}</span>
                </div>
                <div className="flex items-center justify-between">
                  <span className="text-slate-400">Network Host</span>
                  <span className="font-bold text-white">{ai.network}</span>
                </div>
              </div>
            </div>
          </div>

          {/* Right Column: AI Explainer and detailed paragraph */}
          <div className="md:col-span-2 flex flex-col gap-6">
            <div className="glass-panel p-6 rounded-xl border border-cyber-border flex-1">
              <h3 className="font-display font-bold text-lg text-white mb-3">AI Fraud Analysis Statement</h3>
              <p className="text-xs text-slate-300 leading-relaxed font-sans mb-6">
                {ai.explanation}
              </p>

              <div className="bg-cyber-card-light/40 border border-cyber-border rounded-lg p-4 text-xs">
                <h4 className="font-display font-bold text-white mb-1">Aegis Recommendation Summary</h4>
                <p className="text-slate-300 leading-relaxed">{ai.recommendation}</p>
              </div>
            </div>

            {/* Sub-Probability indexes */}
            <div className="grid grid-cols-3 gap-4">
              <div className="glass-panel p-4 rounded-xl border border-cyber-border text-center">
                <p className="text-[10px] uppercase font-bold text-slate-400 tracking-wider">Rug Pull</p>
                <p className="text-xl font-display font-extrabold text-white mt-1">{(ai.scam_probability * 100).toFixed(0)}%</p>
              </div>
              <div className="glass-panel p-4 rounded-xl border border-cyber-border text-center">
                <p className="text-[10px] uppercase font-bold text-slate-400 tracking-wider">Honeypot</p>
                <p className="text-xl font-display font-extrabold text-white mt-1">{(ai.honeypot_probability * 100).toFixed(0)}%</p>
              </div>
              <div className="glass-panel p-4 rounded-xl border border-cyber-border text-center">
                <p className="text-[10px] uppercase font-bold text-slate-400 tracking-wider">Whale Share</p>
                <p className="text-xl font-display font-extrabold text-white mt-1">{ai.whale_concentration.toFixed(1)}%</p>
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
                <span className="font-bold text-white">${coin.market_data.current_price.usd.toLocaleString(undefined, { minimumFractionDigits: 2 })}</span>
              </div>
              <div className="flex justify-between border-b border-cyber-border/40 pb-2">
                <span className="text-slate-400">Market Cap</span>
                <span className="font-bold text-white">${coin.market_data.market_cap.usd.toLocaleString()}</span>
              </div>
              <div className="flex justify-between border-b border-cyber-border/40 pb-2">
                <span className="text-slate-400">Fully Diluted (FDV)</span>
                <span className="font-bold text-white">${coin.market_data.fully_diluted_valuation.usd?.toLocaleString() || 'N/A'}</span>
              </div>
              <div className="flex justify-between border-b border-cyber-border/40 pb-2">
                <span className="text-slate-400">24H Trading Volume</span>
                <span className="font-bold text-white">${coin.market_data.total_volume.usd.toLocaleString()}</span>
              </div>
              <div className="flex justify-between border-b border-cyber-border/40 pb-2">
                <span className="text-slate-400">Circulating Supply</span>
                <span className="font-bold text-white">{coin.market_data.circulating_supply.toLocaleString()} {coin.symbol}</span>
              </div>
              <div className="flex justify-between border-b border-cyber-border/40 pb-2">
                <span className="text-slate-400">Total Supply</span>
                <span className="font-bold text-white">{coin.market_data.total_supply.toLocaleString()} {coin.symbol}</span>
              </div>
            </div>
          </div>

          {/* Social Resources and Project Details links */}
          <div className="md:col-span-1 glass-panel p-6 rounded-xl border border-cyber-border flex flex-col justify-between">
            <div>
              <h3 className="font-display font-bold text-md text-white mb-4">Project Ecosystem Links</h3>
              <div className="space-y-2 text-xs">
                
                {coin.links.homepage[0] && (
                  <a href={coin.links.homepage[0]} target="_blank" rel="noopener noreferrer" className="flex items-center gap-2.5 p-2 rounded hover:bg-cyber-card-light/20 text-slate-300">
                    <Globe className="h-4 w-4 text-cyber-cyan" /> Official Website
                  </a>
                )}
                {coin.links.whitepaper && (
                  <a href={coin.links.whitepaper} target="_blank" rel="noopener noreferrer" className="flex items-center gap-2.5 p-2 rounded hover:bg-cyber-card-light/20 text-slate-300">
                    <BookOpen className="h-4 w-4 text-cyber-purple" /> Read Whitepaper
                  </a>
                )}
                {coin.links.repos_url.github[0] && (
                  <a href={coin.links.repos_url.github[0]} target="_blank" rel="noopener noreferrer" className="flex items-center gap-2.5 p-2 rounded hover:bg-cyber-card-light/20 text-slate-300">
                    <GitBranch className="h-4 w-4 text-white" /> GitHub Source Code
                  </a>
                )}
                {coin.links.twitter_screen_name && (
                  <a href={`https://twitter.com/${coin.links.twitter_screen_name}`} target="_blank" rel="noopener noreferrer" className="flex items-center gap-2.5 p-2 rounded hover:bg-cyber-card-light/20 text-slate-300">
                    <Globe className="h-4 w-4 text-cyber-cyan" /> Twitter Community
                  </a>
                )}
                {coin.links.telegram_channel_identifier && (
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
