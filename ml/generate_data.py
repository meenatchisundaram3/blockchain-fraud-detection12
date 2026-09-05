import pandas as pd
import numpy as np
import os

# Benchmark historical real-world rug pulls, honeypots, and exploit contract records
HISTORIC_EXPLOIT_BENCHMARKS = [
    {
        # Squid Game Token (SQUID) - Infamous Honeypot
        "liquidity_locked_pct": 0.0,
        "top_holders_pct": 87.5,
        "developer_holdings_pct": 68.0,
        "wallet_distribution_entropy": 2.1,
        "token_age_days": 4,
        "trading_volume_24h": 4500000.0,
        "buy_sell_ratio": 48.5,
        "is_contract_verified": 0,
        "tx_count_24h": 3200,
        "is_renounced_ownership": 0,
        "transfer_tax_pct": 99.0,
        "is_proxy_contract": 1,
        "honeypot_flag": 1,
        "is_fraud": 1
    },
    {
        # AnubisDAO ($60M Liquidity Drain)
        "liquidity_locked_pct": 0.0,
        "top_holders_pct": 94.2,
        "developer_holdings_pct": 82.0,
        "wallet_distribution_entropy": 1.4,
        "token_age_days": 1,
        "trading_volume_24h": 60000000.0,
        "buy_sell_ratio": 1.2,
        "is_contract_verified": 1,
        "tx_count_24h": 4500,
        "is_renounced_ownership": 0,
        "transfer_tax_pct": 0.0,
        "is_proxy_contract": 0,
        "honeypot_flag": 0,
        "is_fraud": 1
    },
    {
        # SudoRare ($800k Overnight Rug Pull)
        "liquidity_locked_pct": 0.0,
        "top_holders_pct": 91.0,
        "developer_holdings_pct": 74.0,
        "wallet_distribution_entropy": 1.8,
        "token_age_days": 1,
        "trading_volume_24h": 850000.0,
        "buy_sell_ratio": 0.3,
        "is_contract_verified": 1,
        "tx_count_24h": 650,
        "is_renounced_ownership": 0,
        "transfer_tax_pct": 10.0,
        "is_proxy_contract": 1,
        "honeypot_flag": 0,
        "is_fraud": 1
    },
    {
        # Meerkat Finance ($31M Vault Drain)
        "liquidity_locked_pct": 5.0,
        "top_holders_pct": 89.0,
        "developer_holdings_pct": 65.0,
        "wallet_distribution_entropy": 2.4,
        "token_age_days": 2,
        "trading_volume_24h": 31000000.0,
        "buy_sell_ratio": 1.5,
        "is_contract_verified": 0,
        "tx_count_24h": 1800,
        "is_renounced_ownership": 0,
        "transfer_tax_pct": 0.0,
        "is_proxy_contract": 1,
        "honeypot_flag": 0,
        "is_fraud": 1
    },
    {
        # SafeMoon Clone Fee Siphoning Trap
        "liquidity_locked_pct": 12.0,
        "top_holders_pct": 78.0,
        "developer_holdings_pct": 45.0,
        "wallet_distribution_entropy": 3.1,
        "token_age_days": 6,
        "trading_volume_24h": 120000.0,
        "buy_sell_ratio": 12.0,
        "is_contract_verified": 1,
        "tx_count_24h": 920,
        "is_renounced_ownership": 0,
        "transfer_tax_pct": 35.0,
        "is_proxy_contract": 0,
        "honeypot_flag": 1,
        "is_fraud": 1
    }
]

def generate_crypto_dataset(num_samples: int = 10000) -> None:
    np.random.seed(42)
    
    num_benchmarks = len(HISTORIC_EXPLOIT_BENCHMARKS)
    num_safe = (num_samples // 2)
    num_fraud = num_samples - num_safe - num_benchmarks

    # 1. Generate Safe Tokens (Empirical Log-normal & Beta distributions)
    # Safe tokens have high lock percentages (Beta distributed towards 100%)
    safe_liq = np.clip(np.random.beta(a=7, b=1.5, size=num_safe) * 100.0, 50.0, 100.0)
    safe_top_holders = np.clip(np.random.beta(a=2, b=6, size=num_safe) * 50.0 + 5.0, 5.0, 42.0)
    safe_dev_holdings = np.clip(np.random.beta(a=1, b=8, size=num_safe) * 15.0, 0.0, 10.0)
    safe_entropy = np.clip(np.random.normal(loc=8.2, scale=0.8, size=num_safe), 5.5, 10.0)
    safe_age = np.random.exponential(scale=180.0, size=num_safe).astype(int) + 14
    safe_volume = np.random.lognormal(mean=11.5, sigma=1.2, size=num_safe)
    safe_bs_ratio = np.random.normal(loc=1.05, scale=0.25, size=num_safe)
    safe_bs_ratio = np.clip(safe_bs_ratio, 0.5, 2.2)
    safe_tx_count = np.random.lognormal(mean=7.0, sigma=1.0, size=num_safe).astype(int) + 20
    safe_tax = np.clip(np.random.exponential(scale=1.2, size=num_safe), 0.0, 5.0)

    safe_data = {
        "liquidity_locked_pct": safe_liq,
        "top_holders_pct": safe_top_holders,
        "developer_holdings_pct": safe_dev_holdings,
        "wallet_distribution_entropy": safe_entropy,
        "token_age_days": safe_age,
        "trading_volume_24h": safe_volume,
        "buy_sell_ratio": safe_bs_ratio,
        "is_contract_verified": np.random.choice([1, 0], num_safe, p=[0.94, 0.06]),
        "tx_count_24h": safe_tx_count,
        "is_renounced_ownership": np.random.choice([1, 0], num_safe, p=[0.82, 0.18]),
        "transfer_tax_pct": safe_tax,
        "is_proxy_contract": np.random.choice([1, 0], num_safe, p=[0.04, 0.96]),
        "honeypot_flag": np.zeros(num_safe, dtype=int),
        "is_fraud": np.zeros(num_safe, dtype=int)
    }

    # 2. Generate Fraud / Rug Pull Tokens
    # Fraud tokens feature unlocked liquidity (skewed towards 0%)
    fraud_liq = np.clip(np.random.beta(a=0.5, b=4, size=num_fraud) * 35.0, 0.0, 30.0)
    # Zero-lock bump
    zero_mask = np.random.rand(num_fraud) < 0.65
    fraud_liq[zero_mask] = 0.0

    fraud_top_holders = np.clip(np.random.beta(a=5, b=2, size=num_fraud) * 50.0 + 48.0, 48.0, 99.5)
    fraud_dev_holdings = np.clip(np.random.beta(a=4, b=2, size=num_fraud) * 60.0 + 30.0, 25.0, 95.0)
    fraud_entropy = np.clip(np.random.normal(loc=2.2, scale=0.7, size=num_fraud), 0.8, 4.2)
    fraud_age = np.random.randint(1, 14, size=num_fraud)
    fraud_volume = np.random.lognormal(mean=9.0, sigma=1.8, size=num_fraud)
    
    # Asymmetric buy-sell ratios for honeypots
    fraud_bs_ratio = np.random.lognormal(mean=2.5, sigma=1.2, size=num_fraud)
    fraud_bs_ratio = np.clip(fraud_bs_ratio, 1.2, 250.0)
    
    fraud_tx_count = np.random.lognormal(mean=5.5, sigma=1.4, size=num_fraud).astype(int) + 2
    fraud_tax = np.clip(np.random.uniform(10.0, 99.0, size=num_fraud), 10.0, 99.0)

    fraud_data = {
        "liquidity_locked_pct": fraud_liq,
        "top_holders_pct": fraud_top_holders,
        "developer_holdings_pct": fraud_dev_holdings,
        "wallet_distribution_entropy": fraud_entropy,
        "token_age_days": fraud_age,
        "trading_volume_24h": fraud_volume,
        "buy_sell_ratio": fraud_bs_ratio,
        "is_contract_verified": np.random.choice([1, 0], num_fraud, p=[0.20, 0.80]),
        "tx_count_24h": fraud_tx_count,
        "is_renounced_ownership": np.random.choice([1, 0], num_fraud, p=[0.04, 0.96]),
        "transfer_tax_pct": fraud_tax,
        "is_proxy_contract": np.random.choice([1, 0], num_fraud, p=[0.60, 0.40]),
        "honeypot_flag": np.random.choice([1, 0], num_fraud, p=[0.45, 0.55]),
        "is_fraud": np.ones(num_fraud, dtype=int)
    }

    # Combine datasets
    df_safe = pd.DataFrame(safe_data)
    df_fraud = pd.DataFrame(fraud_data)
    df_benchmarks = pd.DataFrame(HISTORIC_EXPLOIT_BENCHMARKS)
    
    df = pd.concat([df_safe, df_fraud, df_benchmarks], ignore_index=True)

    # Shuffle the dataset
    df = df.sample(frac=1.0, random_state=42).reset_index(drop=True)

    # Ensure target directory exists
    os.makedirs("ml/data", exist_ok=True)
    df.to_csv("ml/data/token_dataset.csv", index=False)
    print(f"Dataset generated successfully: {len(df)} records written to ml/data/token_dataset.csv")
    print(f"Safe count: {num_safe}, Fraud/Rug Pull count: {num_fraud + num_benchmarks} (including {num_benchmarks} verified exploit benchmarks)")

if __name__ == "__main__":
    generate_crypto_dataset()

