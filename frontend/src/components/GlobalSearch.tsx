import React, { useState, useEffect, useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import { Search, Loader2, Star, History, TrendingUp, Compass } from 'lucide-react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '../services/api';

interface SuggestionItem {
  id: string;
  name: string;
  symbol: string;
  market_cap_rank: number | null;
  thumb: string;
  type: 'coin' | 'contract' | 'wallet';
}

interface FavoriteItem {
  coin_id: string;
  name: string;
  symbol: string;
  logo_url: string;
}

interface RecentSearchItem {
  query_term: string;
  category: string;
  target_id: string;
}

const GlobalSearch: React.FC = () => {
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const [query, setQuery] = useState('');
  const [isOpen, setIsOpen] = useState(false);
  const dropdownRef = useRef<HTMLDivElement>(null);

  // Close dropdown on click outside
  useEffect(() => {
    const clickHandler = (e: MouseEvent) => {
      if (dropdownRef.current && !dropdownRef.current.contains(e.target as Node)) {
        setIsOpen(false);
      }
    };
    document.addEventListener('mousedown', clickHandler);
    return () => document.removeEventListener('mousedown', clickHandler);
  }, []);

  // 1. Autocomplete query hook
  const { data: suggestions, isFetching } = useQuery<{ coins: SuggestionItem[] }>({
    queryKey: ['autocomplete', query],
    queryFn: async () => {
      if (!query.trim()) return { coins: [] };
      const response = await api.get(`/search/autocomplete?query=${encodeURIComponent(query.trim())}`);
      return response.data;
    },
    enabled: query.trim().length > 0,
    staleTime: 60000, // Cache for 1 min
  });

  // 2. Fetch favorites
  const { data: favorites } = useQuery<FavoriteItem[]>({
    queryKey: ['search-favorites'],
    queryFn: async () => {
      const response = await api.get('/search/favorites');
      return response.data;
    },
    enabled: isOpen,
  });

  // 3. Fetch recents
  const { data: recents } = useQuery<RecentSearchItem[]>({
    queryKey: ['search-recent'],
    queryFn: async () => {
      const response = await api.get('/search/recent');
      return response.data;
    },
    enabled: isOpen,
  });

  // 4. Log search mutation
  const logSearchMutation = useMutation<void, any, { term: string; cat: string; target: string }>({
    mutationFn: async (payload) => {
      await api.post('/search/recent', {
        query_term: payload.term,
        category: payload.cat,
        target_id: payload.target,
      });
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['search-recent'] });
    },
  });

  const handleSubmit = (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    const trimmed = query.trim();
    if (!trimmed) return;
    setIsOpen(false);

    if (/^0x[a-fA-F0-9]{40}$/i.test(trimmed)) {
      navigate(`/wallet-analyzer?address=${trimmed}`);
    } else {
      navigate(`/search-portal?id=${encodeURIComponent(trimmed)}`);
    }
  };

  const handleSelect = (item: SuggestionItem) => {
    setQuery('');
    setIsOpen(false);
    
    // Log search history
    logSearchMutation.mutate({
      term: item.name,
      cat: item.type,
      target: item.id,
    });

    if (item.type === 'contract') {
      navigate(`/token-analyzer?address=${item.id}`);
    } else if (item.type === 'wallet') {
      navigate(`/wallet-analyzer?address=${item.id}`);
    } else {
      navigate(`/search-portal?id=${item.id}`);
    }
  };

  const handleSelectRecent = (recent: RecentSearchItem) => {
    setQuery('');
    setIsOpen(false);
    
    if (recent.category === 'contract') {
      navigate(`/token-analyzer?address=${recent.target_id}`);
    } else if (recent.category === 'wallet') {
      navigate(`/wallet-analyzer?address=${recent.target_id}`);
    } else {
      navigate(`/search-portal?id=${recent.target_id}`);
    }
  };

  const defaultTrending = [
    { id: 'bitcoin', name: 'Bitcoin', symbol: 'BTC', thumb: 'https://assets.coingecko.com/coins/images/1/thumb/bitcoin.png' },
    { id: 'ethereum', name: 'Ethereum', symbol: 'ETH', thumb: 'https://assets.coingecko.com/coins/images/279/thumb/ethereum.png' },
    { id: 'solana', name: 'Solana', symbol: 'SOL', thumb: 'https://assets.coingecko.com/coins/images/4128/thumb/solana.png' },
    { id: 'pepe', name: 'Pepe', symbol: 'PEPE', thumb: 'https://assets.coingecko.com/coins/images/30283/thumb/pepe.png' },
  ];

  return (
    <div ref={dropdownRef} className="relative w-full max-w-sm md:max-w-md">
      <form onSubmit={handleSubmit} className="relative">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
        <input
          type="text"
          value={query}
          onFocus={() => setIsOpen(true)}
          onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'Enter') {
              handleSubmit();
            }
          }}
          placeholder="Search by name, symbol, ID, contract/wallet (0x...)"
          className="w-full bg-cyber-bg border border-cyber-border rounded-lg pl-10 pr-10 py-1.5 text-xs text-white focus:outline-none focus:border-cyber-cyan transition-colors"
        />
        {isFetching && (
          <Loader2 className="absolute right-3 top-1/2 -translate-y-1/2 h-3.5 w-3.5 text-cyber-cyan animate-spin" />
        )}
      </form>

      {isOpen && (
        <div className="absolute left-0 right-0 top-10 bg-cyber-card border border-cyber-border rounded-xl shadow-2xl glass-panel p-4 z-50 text-left text-xs max-h-[420px] overflow-y-auto font-sans">
          
          {query.trim().length > 0 ? (
            // Autocomplete Results list
            <div>
              <h4 className="text-[10px] text-cyber-cyan font-bold uppercase tracking-wider mb-2 flex items-center gap-1.5">
                <Compass className="h-3 w-3" /> Suggestions Matches
              </h4>
              {suggestions && suggestions.coins.length > 0 ? (
                <div className="space-y-1">
                  {suggestions.coins.map((item) => (
                    <button
                      key={`${item.type}-${item.id}`}
                      onClick={() => handleSelect(item)}
                      className="w-full flex items-center justify-between p-2 rounded-lg hover:bg-cyber-card-light/40 transition-colors"
                    >
                      <div className="flex items-center gap-3">
                        <img src={item.thumb} alt={item.name} className="h-5 w-5 rounded-full object-contain bg-slate-900" />
                        <div>
                          <span className="font-bold text-slate-200">{item.name}</span>
                          <span className="text-[10px] text-slate-400 font-mono ml-2 uppercase">{item.symbol}</span>
                        </div>
                      </div>
                      <span className="text-[9px] font-bold px-1.5 py-0.5 rounded uppercase tracking-wider bg-cyber-bg/60 text-slate-400 border border-cyber-border/40">
                        {item.type === 'contract' ? 'Code Audit' : item.type === 'wallet' ? 'Wallet Forensics' : `Rank #${item.market_cap_rank || 'N/A'}`}
                      </span>
                    </button>
                  ))}
                </div>
              ) : (
                <p className="text-slate-400 text-center py-4">No matching results found.</p>
              )}
            </div>
          ) : (
            // Quick Panel: Recents, Favorites, Trending
            <div className="space-y-4">
              {/* Favorites list */}
              {favorites && favorites.length > 0 && (
                <div>
                  <h4 className="text-[10px] text-cyber-yellow font-bold uppercase tracking-wider mb-2 flex items-center gap-1.5">
                    <Star className="h-3 w-3 fill-cyber-yellow text-cyber-yellow" /> Bookmarked Favorites
                  </h4>
                  <div className="grid grid-cols-2 gap-2">
                    {favorites.map((fav) => (
                      <button
                        key={fav.coin_id}
                        onClick={() => handleSelect({ id: fav.coin_id, name: fav.name, symbol: fav.symbol, market_cap_rank: null, thumb: fav.logo_url, type: 'coin' })}
                        className="flex items-center gap-2 p-1.5 rounded bg-cyber-card-light/10 border border-cyber-border/30 hover:border-cyber-cyan transition-colors"
                      >
                        <img src={fav.logo_url} alt={fav.name} className="h-4 w-4 rounded-full" />
                        <span className="font-bold text-slate-300 truncate">{fav.symbol}</span>
                      </button>
                    ))}
                  </div>
                </div>
              )}

              {/* Recent Searches */}
              {recents && recents.length > 0 && (
                <div>
                  <h4 className="text-[10px] text-cyber-purple font-bold uppercase tracking-wider mb-2 flex items-center gap-1.5">
                    <History className="h-3 w-3" /> Recent Searches
                  </h4>
                  <div className="space-y-1">
                    {recents.map((rec, i) => (
                      <button
                        key={`${rec.target_id}-${i}`}
                        onClick={() => handleSelectRecent(rec)}
                        className="w-full flex items-center justify-between p-2 rounded hover:bg-cyber-card-light/20 text-slate-300"
                      >
                        <span className="font-semibold">{rec.query_term}</span>
                        <span className="text-[9px] uppercase text-cyber-text-muted">{rec.category}</span>
                      </button>
                    ))}
                  </div>
                </div>
              )}

              {/* Trending Coins */}
              <div>
                <h4 className="text-[10px] text-cyber-cyan font-bold uppercase tracking-wider mb-2 flex items-center gap-1.5">
                  <TrendingUp className="h-3 w-3" /> Popular Trending
                </h4>
                <div className="space-y-1">
                  {defaultTrending.map((coin) => (
                    <button
                      key={coin.id}
                      onClick={() => handleSelect({ id: coin.id, name: coin.name, symbol: coin.symbol, market_cap_rank: null, thumb: coin.thumb, type: 'coin' })}
                      className="w-full flex items-center justify-between p-2 rounded hover:bg-cyber-card-light/20 text-slate-300"
                    >
                      <div className="flex items-center gap-2">
                        <img src={coin.thumb} alt={coin.name} className="h-4 w-4 rounded-full" />
                        <span className="font-bold text-slate-200">{coin.name}</span>
                        <span className="text-[9px] font-mono text-slate-400 ml-1">{coin.symbol}</span>
                      </div>
                      <span className="text-[9px] text-cyber-cyan font-bold uppercase">View details</span>
                    </button>
                  ))}
                </div>
              </div>
            </div>
          )}

        </div>
      )}
    </div>
  );
};

export default GlobalSearch;
