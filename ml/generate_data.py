import pandas as pd
import numpy as np
import os

def generate_crypto_dataset(num_samples: int = 10000) -> None:
    np.random.seed(42)
    
    # Half safe, half fraud to avoid class imbalance issues during training
    num_safe = num_samples // 2
    num_fraud = num_samples - num_safe

    # 1. Generate Safe Tokens (Class 0)
    safe_data = {
        "liquidity_locked_pct": np.random.uniform(65.0, 100.0, num_safe),
        "top_holders_pct": np.random.uniform(10.0, 38.0, num_safe),
        "developer_holdings_pct": np.random.uniform(0.0, 8.0, num_safe),
        "wallet_distribution_entropy": np.random.uniform(6.5, 9.8, num_safe),
        "token_age_days": np.random.randint(15, 730, num_safe),
        "trading_volume_24h": np.random.uniform(10000.0, 2000000.0, num_safe),
        "buy_sell_ratio": np.random.uniform(0.8, 1.8, num_safe),
        "is_contract_verified": np.random.choice([1, 0], num_safe, p=[0.92, 0.08]),
        "tx_count_24h": np.random.randint(50, 6000, num_safe),
        "is_renounced_ownership": np.random.choice([1, 0], num_safe, p=[0.80, 0.20]),
        "is_fraud": np.zeros(num_safe, dtype=int)
    }

    # 2. Generate Fraud / Rug Pull Tokens (Class 1)
    # Generate locked liquidity with concatenation
    locked_arr = np.concatenate([
        np.random.uniform(0.0, 25.0, num_fraud // 2),  # Low lock
        np.zeros(num_fraud - (num_fraud // 2))         # Zero lock
    ])
    np.random.shuffle(locked_arr)

    # Generate buy sell ratios with concatenation
    ratio_arr = np.concatenate([
        np.random.uniform(1.1, 4.5, num_fraud // 2),   # Normal-ish ratio
        np.random.uniform(8.0, 150.0, num_fraud - (num_fraud // 2))  # Honeypot ratios
    ])
    np.random.shuffle(ratio_arr)

    fraud_data = {
        "liquidity_locked_pct": locked_arr,
        "top_holders_pct": np.random.uniform(50.0, 98.0, num_fraud),
        "developer_holdings_pct": np.random.uniform(35.0, 90.0, num_fraud),
        "wallet_distribution_entropy": np.random.uniform(1.2, 4.0, num_fraud),
        "token_age_days": np.random.randint(1, 12, num_fraud),
        "trading_volume_24h": np.random.uniform(1000.0, 350000.0, num_fraud),
        "buy_sell_ratio": ratio_arr,
        "is_contract_verified": np.random.choice([1, 0], num_fraud, p=[0.25, 0.75]),
        "tx_count_24h": np.random.randint(5, 1200, num_fraud),
        "is_renounced_ownership": np.random.choice([1, 0], num_fraud, p=[0.05, 0.95]),
        "is_fraud": np.ones(num_fraud, dtype=int)
    }

    # Combine datasets
    df_safe = pd.DataFrame(safe_data)
    df_fraud = pd.DataFrame(fraud_data)
    df = pd.concat([df_safe, df_fraud], ignore_index=True)

    # Shuffle the dataset
    df = df.sample(frac=1.0, random_state=42).reset_index(drop=True)

    # Ensure target directory exists
    os.makedirs("ml/data", exist_ok=True)
    df.to_csv("ml/data/token_dataset.csv", index=False)
    print(f"Dataset generated successfully: 10,000 records written to ml/data/token_dataset.csv")
    print(f"Safe count: {num_safe}, Fraud/Rug Pull count: {num_fraud}")

if __name__ == "__main__":
    generate_crypto_dataset()
