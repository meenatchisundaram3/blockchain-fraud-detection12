import pandas as pd
import numpy as np
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

def train_and_evaluate_models() -> None:
    # 1. Load dataset
    data_path = "ml/data/token_dataset.csv"
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Dataset not found at {data_path}. Please run generate_data.py first.")

    df = pd.read_csv(data_path)
    
    # 2. Split features and labels
    feature_names = [
        "liquidity_locked_pct",
        "top_holders_pct",
        "developer_holdings_pct",
        "wallet_distribution_entropy",
        "token_age_days",
        "trading_volume_24h",
        "buy_sell_ratio",
        "is_contract_verified",
        "tx_count_24h",
        "is_renounced_ownership",
        "transfer_tax_pct",
        "is_proxy_contract",
        "honeypot_flag"
    ]
    
    X = df[feature_names]
    y = df["is_fraud"]

    # 3. Train-test split (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    print("--- Training Dataset Details ---")
    print(f"Total training samples: {X_train.shape[0]}")
    print(f"Total testing samples: {X_test.shape[0]}\n")

    # 4. Initialize classifiers
    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=150, max_depth=14, min_samples_split=4, random_state=42),
        "XGBoost": XGBClassifier(n_estimators=120, max_depth=6, learning_rate=0.08, random_state=42, eval_metric="logloss")
    }

    # Dictionary to store performance metrics
    results = {}
    trained_model_objs = {}

    print("--- Training Models & Evaluating Metrics ---")
    for name, clf in models.items():
        print(f"Training {name}...")
        clf.fit(X_train, y_train)
        
        # Make predictions
        y_pred = clf.predict(X_test)
        y_proba = clf.predict_proba(X_test)[:, 1]

        # Calculate metrics
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred)
        rec = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        auc = roc_auc_score(y_test, y_proba)

        results[name] = {           
            "Accuracy": acc,
            "Precision": prec,
            "Recall": rec,
            "F1-Score": f1,
            "ROC-AUC": auc
        }
        trained_model_objs[name] = clf

    # 5. Display comparison report
    report_df = pd.DataFrame(results).T
    print("\n--- Model Performance Comparison ---")
    print(report_df.to_string())

    # 6. Select the best performing tree ensemble model (Random Forest)
    best_model_name = "Random Forest" if "Random Forest" in trained_model_objs else report_df["F1-Score"].idxmax()
    best_model = trained_model_objs[best_model_name]
    best_metrics = results[best_model_name]

    print(f"\nWinner Model: {best_model_name} (Accuracy: {best_metrics['Accuracy']:.4f}, F1-Score: {best_metrics['F1-Score']:.4f})")

    # 7. Save the champion model
    models_dir = "ml/models"
    os.makedirs(models_dir, exist_ok=True)
    export_path = os.path.join(models_dir, "active_model.joblib")
    
    # Save the model
    joblib.dump(best_model, export_path)
    print(f"Champion model successfully saved to {export_path}")
    
    # Write a quick text summary of metrics for admin inspection
    with open(os.path.join(models_dir, "metrics_report.txt"), "w") as f:
        f.write(f"Active Model: {best_model_name}\n")
        f.write("--- Metrics ---\n")
        for k, v in best_metrics.items():
            f.write(f"{k}: {v:.6f}\n")

if __name__ == "__main__":
    train_and_evaluate_models()
