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

    # 4. Initialize multi-model classifiers
    from sklearn.neural_network import MLPClassifier
    from sklearn.ensemble import VotingClassifier

    base_models = {
        "Random Forest": RandomForestClassifier(n_estimators=150, max_depth=14, min_samples_split=4, random_state=42),
        "XGBoost": XGBClassifier(n_estimators=120, max_depth=6, learning_rate=0.08, random_state=42, eval_metric="logloss"),
        "Neural Network (MLP)": MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=500, random_state=42, early_stopping=True),
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42)
    }

    # Dictionary to store performance metrics
    results = {}
    trained_model_objs = {}

    print("--- Training Multi-Model Classifiers & Evaluating Metrics ---")
    for name, clf in base_models.items():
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

    # Build Voting Ensemble (Soft Voting using Random Forest + XGBoost + Neural Net)
    ensemble_clf = VotingClassifier(
        estimators=[
            ("rf", trained_model_objs["Random Forest"]),
            ("xgb", trained_model_objs["XGBoost"]),
            ("mlp", trained_model_objs["Neural Network (MLP)"])
        ],
        voting="soft",
        weights=[0.40, 0.35, 0.25]
    )
    # Fit ensemble on training set
    ensemble_clf.fit(X_train, y_train)
    y_pred_ens = ensemble_clf.predict(X_test)
    y_proba_ens = ensemble_clf.predict_proba(X_test)[:, 1]
    results["Voting Ensemble (Hybrid)"] = {
        "Accuracy": accuracy_score(y_test, y_pred_ens),
        "Precision": precision_score(y_test, y_pred_ens),
        "Recall": recall_score(y_test, y_pred_ens),
        "F1-Score": f1_score(y_test, y_pred_ens),
        "ROC-AUC": roc_auc_score(y_test, y_proba_ens)
    }
    trained_model_objs["Voting Ensemble (Hybrid)"] = ensemble_clf

    # 5. Display comparison report
    report_df = pd.DataFrame(results).T
    print("\n--- Multi-Model Performance Comparison Matrix ---")
    print(report_df.to_string())

    # 6. Select the best performing models
    champion_rf = trained_model_objs["Random Forest"]
    champion_xgb = trained_model_objs["XGBoost"]
    champion_mlp = trained_model_objs["Neural Network (MLP)"]
    champion_ensemble = trained_model_objs["Voting Ensemble (Hybrid)"]

    print(f"\nChampion Ensemble Accuracy: {results['Voting Ensemble (Hybrid)']['Accuracy']:.4f}, F1-Score: {results['Voting Ensemble (Hybrid)']['F1-Score']:.4f}")

    # 7. Save the champion model and ensemble package
    models_dir = "ml/models"
    os.makedirs(models_dir, exist_ok=True)
    export_path = os.path.join(models_dir, "active_model.joblib")
    ensemble_export_path = os.path.join(models_dir, "ensemble_models.joblib")
    
    # Save Random Forest as default active_model for backward compatibility
    joblib.dump(champion_rf, export_path)
    print(f"Active model successfully saved to {export_path}")

    # Save full multi-model ensemble package
    ensemble_payload = {
        "models": {
            "Random Forest": champion_rf,
            "XGBoost": champion_xgb,
            "Neural Network (MLP)": champion_mlp,
            "Voting Ensemble": champion_ensemble
        },
        "metrics": results,
        "feature_names": feature_names,
        "weights": {"Random Forest": 0.40, "XGBoost": 0.35, "Neural Network (MLP)": 0.25}
    }
    joblib.dump(ensemble_payload, ensemble_export_path)
    print(f"Multi-Model Ensemble package saved to {ensemble_export_path}")
    
    # Write a comprehensive metrics report for inspection and presentations
    with open(os.path.join(models_dir, "metrics_report.txt"), "w") as f:
        f.write("========================================================================\n")
        f.write("       AEGIS AI: MULTI-MODEL ENSEMBLE BENCHMARK & EVALUATION REPORT     \n")
        f.write("========================================================================\n\n")
        f.write(report_df.to_string())
        f.write("\n\n--- Active Ensemble Weights ---\n")
        f.write("Random Forest (150 Trees):       40% Weight (Tabular on-chain heuristics)\n")
        f.write("XGBoost (Gradient Boosted):       35% Weight (Hard boundary classification)\n")
        f.write("Neural Network (MLP 64x32):      25% Weight (Non-linear regularizer)\n")

if __name__ == "__main__":
    train_and_evaluate_models()
