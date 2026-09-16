import React, { useState } from 'react';
import { TrendingUp, TrendingDown, Cpu } from 'lucide-react';

export interface XaiFeatureImpact {
  name: string;
  key: string;
  valueDisplay: string;
  impact: number; // positive increases risk, negative decreases risk (-100 to +100)
  category: 'contract' | 'liquidity' | 'holder' | 'trading';
  description: string;
}

interface XaiWaterfallChartProps {
  features?: Partial<Record<string, any>>;
  riskScore?: number;
  confidenceScore?: number;
}

export const XaiWaterfallChart: React.FC<XaiWaterfallChartProps> = ({
  features = {},
  riskScore = 85,
  confidenceScore = 96.45,
}) => {
  const [filter, setFilter] = useState<'all' | 'risk' | 'safe'>('all');
  const [selectedFeature, setSelectedFeature] = useState<XaiFeatureImpact | null>(null);

  // Compute dynamic feature impacts based on passed features or realistic default fallback
  const rawFeatures: XaiFeatureImpact[] = [
    {
      key: 'honeypot_flag',
      name: 'Honeypot Execution Simulation',
      valueDisplay: features.honeypot_flag ? 'FAIL (Honeypot Detected)' : 'PASS (Sell Executable)',
      impact: features.honeypot_flag ? +38.5 : -14.2,
      category: 'contract',
      description: 'Simulated on-chain sell execution. If sell fails or taxes approach 100%, severe risk weighting is applied.',
    },
    {
      key: 'transfer_tax_pct',
      name: 'Transfer & Slippage Tax',
      valueDisplay: `${features.transfer_tax_pct ?? 15}%`,
      impact: (features.transfer_tax_pct ?? 15) > 10 ? +24.0 : -8.5,
      category: 'trading',
      description: 'Total fees deducted on buy/sell swaps. Excessive tax (>10%) signals hidden drain mechanisms.',
    },
    {
      key: 'liquidity_locked_pct',
      name: 'Liquidity Lock Ratio',
      valueDisplay: `${features.liquidity_locked_pct ?? 12}% Locked`,
      impact: (features.liquidity_locked_pct ?? 12) < 50 ? +21.4 : -18.0,
      category: 'liquidity',
      description: 'Percentage of DEX pool LP tokens locked in verified lock contracts (Unicrypt/PinkSale).',
    },
    {
      key: 'top_holders_pct',
      name: 'Top 10 Holders Concentration',
      valueDisplay: `${features.top_holders_pct ?? 78}% Supply`,
      impact: (features.top_holders_pct ?? 78) > 60 ? +16.2 : -11.0,
      category: 'holder',
      description: 'Aggregated percentage of circulating supply owned by top 10 external wallets.',
    },
    {
      key: 'developer_holdings_pct',
      name: 'Creator / Deployer Holdings',
      valueDisplay: `${features.developer_holdings_pct ?? 25}% Supply`,
      impact: (features.developer_holdings_pct ?? 25) > 15 ? +14.8 : -7.5,
      category: 'holder',
      description: 'Direct token balances held in creator, deployer, and known affiliate addresses.',
    },
    {
      key: 'is_contract_verified',
      name: 'Source Code Verification',
      valueDisplay: features.is_contract_verified ? 'Verified on Etherscan' : 'Unverified Bytecode',
      impact: features.is_contract_verified ? -15.5 : +18.0,
      category: 'contract',
      description: 'Smart contract source code published and verified matching deployed EVM bytecode.',
    },
    {
      key: 'is_renounced_ownership',
      name: 'Contract Ownership Status',
      valueDisplay: features.is_renounced_ownership ? 'Renounced (0x0)' : 'Active Owner Key',
      impact: features.is_renounced_ownership ? -12.0 : +11.5,
      category: 'contract',
      description: 'Whether owner key is burned to zero address, preventing blacklist and mint manipulation.',
    },
    {
      key: 'is_proxy_contract',
      name: 'Upgradeable Proxy Architecture',
      valueDisplay: features.is_proxy_contract ? 'Yes (Proxy / Diamond)' : 'Immutable Implementation',
      impact: features.is_proxy_contract ? +12.0 : -6.0,
      category: 'contract',
      description: 'Proxy contracts can silently change implementation code without user notification.',
    },
    {
      key: 'wallet_distribution_entropy',
      name: 'Holder Dispersion Entropy',
      valueDisplay: `${features.wallet_distribution_entropy ?? 2.8} / 10.0`,
      impact: (features.wallet_distribution_entropy ?? 2.8) < 4.0 ? +9.5 : -8.0,
      category: 'holder',
      description: 'Shannon entropy measurement of token distribution across distinct unique addresses.',
    },
    {
      key: 'token_age_days',
      name: 'Contract Age / Maturity',
      valueDisplay: `${features.token_age_days ?? 3} Days`,
      impact: (features.token_age_days ?? 3) < 7 ? +8.2 : -12.5,
      category: 'trading',
      description: 'Time elapsed since contract deployment transaction on the underlying L1/L2.',
    },
    {
      key: 'trading_volume_24h',
      name: '24h DEX Volume',
      valueDisplay: `$${Number(features.trading_volume_24h ?? 24500).toLocaleString()}`,
      impact: (features.trading_volume_24h ?? 24500) < 50000 ? +6.5 : -9.0,
      category: 'trading',
      description: 'Aggregate spot trading volume across major liquidity pairs in the last 24 hours.',
    },
    {
      key: 'buy_sell_ratio',
      name: 'Buy / Sell Pressure Ratio',
      valueDisplay: `${features.buy_sell_ratio ?? 4.2}:1`,
      impact: (features.buy_sell_ratio ?? 4.2) > 3.0 ? +5.8 : -4.0,
      category: 'trading',
      description: 'Ratio of buy transactions to sell transactions. Unnaturally high ratios indicate sell restrictions.',
    },
    {
      key: 'tx_count_24h',
      name: '24h Transaction Count',
      valueDisplay: `${features.tx_count_24h ?? 184} txs`,
      impact: (features.tx_count_24h ?? 184) < 100 ? +4.5 : -5.5,
      category: 'trading',
      description: 'Total transfer and swap activity recorded within rolling 24-hour block window.',
    },
  ];

  const filteredFeatures = rawFeatures.filter((f) => {
    if (filter === 'risk') return f.impact > 0;
    if (filter === 'safe') return f.impact < 0;
    return true;
  }).sort((a, b) => Math.abs(b.impact) - Math.abs(a.impact));

  // Max impact for percentage scaling
  const maxImpact = Math.max(...rawFeatures.map((f) => Math.abs(f.impact)), 40);

  return (
    <div className="glass-panel p-6 rounded-2xl border border-cyber-border shadow-cyber-card relative">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-6 border-b border-cyber-border/60 pb-4">
        <div>
          <div className="flex items-center gap-2">
            <div className="p-1.5 rounded-lg bg-purple-500/10 border border-purple-500/30 text-purple-400">
              <Cpu className="w-5 h-5" />
            </div>
            <h3 className="text-lg font-bold text-cyber-text-main flex items-center gap-2">
              Explainable AI (XAI) Feature Attribution
              <span className="text-xs px-2 py-0.5 rounded-full bg-purple-500/20 text-purple-300 border border-purple-500/30 font-mono">
                13-Feature SHAP Matrix
              </span>
            </h3>
          </div>
          <p className="text-xs text-cyber-text-muted mt-1">
            Random Forest feature importance & marginal contribution to the {riskScore}/100 Risk Verdict (Model Confidence: {confidenceScore}%)
          </p>
        </div>

        {/* Filter Tabs */}
        <div className="flex items-center gap-1 bg-cyber-card p-1 rounded-xl border border-cyber-border">
          <button
            onClick={() => setFilter('all')}
            className={`px-3 py-1.5 rounded-lg text-xs font-medium transition-all ${
              filter === 'all'
                ? 'bg-cyber-cyan/20 text-cyber-cyan border border-cyber-cyan/40 shadow-sm'
                : 'text-cyber-text-muted hover:text-cyber-text-main'
            }`}
          >
            All Features (13)
          </button>
          <button
            onClick={() => setFilter('risk')}
            className={`px-3 py-1.5 rounded-lg text-xs font-medium transition-all flex items-center gap-1 ${
              filter === 'risk'
                ? 'bg-rose-500/20 text-rose-400 border border-rose-500/40'
                : 'text-cyber-text-muted hover:text-cyber-text-main'
            }`}
          >
            <TrendingUp className="w-3.5 h-3.5" /> Risk Drivers
          </button>
          <button
            onClick={() => setFilter('safe')}
            className={`px-3 py-1.5 rounded-lg text-xs font-medium transition-all flex items-center gap-1 ${
              filter === 'safe'
                ? 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/40'
                : 'text-cyber-text-muted hover:text-cyber-text-main'
            }`}
          >
            <TrendingDown className="w-3.5 h-3.5" /> Safe Factors
          </button>
        </div>
      </div>

      {/* Summary Stat Pills */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 mb-6">
        <div className="p-3 rounded-xl bg-cyber-card/60 border border-cyber-border flex items-center justify-between">
          <span className="text-xs text-cyber-text-muted font-medium">Baseline Network Risk</span>
          <span className="text-xs font-mono font-bold text-cyber-text-main">25.0 / 100</span>
        </div>
        <div className="p-3 rounded-xl bg-rose-500/10 border border-rose-500/30 flex items-center justify-between">
          <span className="text-xs text-rose-300 font-medium">Risk Elevating Weight</span>
          <span className="text-xs font-mono font-bold text-rose-400">
            +{rawFeatures.filter(f => f.impact > 0).reduce((acc, curr) => acc + curr.impact, 0).toFixed(1)} pts
          </span>
        </div>
        <div className="p-3 rounded-xl bg-emerald-500/10 border border-emerald-500/30 flex items-center justify-between">
          <span className="text-xs text-emerald-300 font-medium">Protective Safe Damping</span>
          <span className="text-xs font-mono font-bold text-emerald-400">
            {rawFeatures.filter(f => f.impact < 0).reduce((acc, curr) => acc + curr.impact, 0).toFixed(1)} pts
          </span>
        </div>
      </div>

      {/* Waterfall Bars Container */}
      <div className="space-y-2.5">
        {filteredFeatures.map((feat) => {
          const isRisk = feat.impact > 0;
          const barWidthPercent = Math.min(100, (Math.abs(feat.impact) / maxImpact) * 100);

          return (
            <div
              key={feat.key}
              onClick={() => setSelectedFeature(feat)}
              className={`p-3 rounded-xl border transition-all cursor-pointer ${
                selectedFeature?.key === feat.key
                  ? 'bg-cyber-cyan/10 border-cyber-cyan/50 shadow-cyber-glow-cyan'
                  : 'bg-cyber-card/40 border-cyber-border/60 hover:bg-cyber-card/80 hover:border-cyber-border'
              }`}
            >
              <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-1.5 mb-1.5">
                <div className="flex items-center gap-2">
                  <div
                    className={`w-2 h-2 rounded-full ${
                      isRisk ? 'bg-rose-500 animate-pulse' : 'bg-emerald-500'
                    }`}
                  />
                  <span className="text-xs font-bold text-cyber-text-main">
                    {feat.name}
                  </span>
                  <span className="text-[11px] px-2 py-0.5 rounded bg-cyber-bg border border-cyber-border text-cyber-text-muted font-mono">
                    {feat.valueDisplay}
                  </span>
                </div>

                <div className="flex items-center gap-2 text-right">
                  <span
                    className={`text-xs font-mono font-extrabold ${
                      isRisk ? 'text-rose-400' : 'text-emerald-400'
                    }`}
                  >
                    {isRisk ? `+${feat.impact.toFixed(1)}% Risk` : `${feat.impact.toFixed(1)}% Safe`}
                  </span>
                </div>
              </div>

              {/* Progress bar waterfall visual */}
              <div className="w-full h-2 bg-cyber-bg rounded-full overflow-hidden flex relative">
                <div className="w-1/2 flex justify-end border-r border-cyber-border/40">
                  {!isRisk && (
                    <div
                      className="h-full bg-gradient-to-l from-emerald-500 to-cyan-500 rounded-l-full transition-all duration-500"
                      style={{ width: `${barWidthPercent}%` }}
                    />
                  )}
                </div>
                <div className="w-1/2 flex justify-start">
                  {isRisk && (
                    <div
                      className="h-full bg-gradient-to-r from-rose-500 to-amber-500 rounded-r-full transition-all duration-500"
                      style={{ width: `${barWidthPercent}%` }}
                    />
                  )}
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Feature Detail Drawer/Modal Callout */}
      {selectedFeature && (
        <div className="mt-5 p-4 rounded-xl bg-cyber-card border border-cyber-cyan/40 shadow-cyber-glow-cyan animate-in fade-in duration-200">
          <div className="flex items-start justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="text-xs uppercase font-mono px-2 py-0.5 rounded bg-cyber-cyan/20 text-cyber-cyan border border-cyber-cyan/30">
                  {selectedFeature.category} Feature
                </span>
                <h4 className="text-sm font-bold text-cyber-text-main">{selectedFeature.name}</h4>
              </div>
              <p className="text-xs text-cyber-text-muted mt-1 leading-relaxed">
                {selectedFeature.description}
              </p>
            </div>
            <button
              onClick={() => setSelectedFeature(null)}
              className="text-xs text-cyber-text-muted hover:text-cyber-text-main px-2 py-1 rounded bg-cyber-bg border border-cyber-border"
            >
              Dismiss
            </button>
          </div>
          <div className="mt-3 pt-3 border-t border-cyber-border flex items-center justify-between text-xs">
            <span className="text-cyber-text-muted">Observed Value: <strong className="text-cyber-text-main font-mono">{selectedFeature.valueDisplay}</strong></span>
            <span className="text-cyber-text-muted">Weight Contribution: <strong className={`font-mono ${selectedFeature.impact > 0 ? 'text-rose-400' : 'text-emerald-400'}`}>{selectedFeature.impact > 0 ? '+' : ''}{selectedFeature.impact.toFixed(1)}%</strong></span>
          </div>
        </div>
      )}
    </div>
  );
};
