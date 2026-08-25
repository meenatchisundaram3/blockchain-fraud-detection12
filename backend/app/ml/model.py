import os
import joblib
import numpy as np
import logging
from typing import Dict, Any, Tuple, List
from app.core.config import settings

logger = logging.getLogger("ml.model")

# Expected feature sequence for ML training and inference
FEATURE_NAMES = [
    "liquidity_locked_pct",
    "top_holders_pct",
    "developer_holdings_pct",
    "wallet_distribution_entropy",
    "token_age_days",
    "trading_volume_24h",
    "buy_sell_ratio",
    "is_contract_verified",
    "tx_count_24h",
    "is_renounced_ownership"
]

class MLInferenceEngine:
    def __init__(self, model_dir: str = "ml/models"):
        self.model_dir = model_dir
        self.model_path = os.path.abspath(os.path.join(settings.DATABASE_URL.replace("sqlite:///./", "").replace("blockchain_fraud_detection.db", ""), "..", model_dir, "active_model.joblib"))
        self.model = None
        self._load_model()

    def _load_model(self):
        """Attempt to load the pre-trained joblib classifier."""
        if os.path.exists(self.model_path):
            try:
                self.model = joblib.load(self.model_path)
                logger.info(f"ML Model: Loaded active classifier successfully from {self.model_path}")
            except Exception as e:
                logger.error(f"ML Model: Failed loading classifier from {self.model_path}: {e}")
        else:
            logger.info("ML Model: No pre-trained active model found. Utilizing baseline heuristic calculations.")

    def predict_token_risk(self, features: Dict[str, Any]) -> Tuple[float, float, float]:
        """
        Calculate risk metrics for a token.
        Returns: Tuple of (risk_score, rug_pull_probability, fraud_probability)
        """
        # If model is loaded, run machine learning inference
        if self.model is not None:
            try:
                # Build feature array in correct sequence
                feature_vector = []
                for name in FEATURE_NAMES:
                    val = features.get(name, 0.0)
                    # Convert boolean/string values to float
                    if isinstance(val, bool):
                        val = 1.0 if val else 0.0
                    feature_vector.append(float(val))

                # Reshape for single sample prediction
                X = np.array(feature_vector).reshape(1, -1)
                
                # Predict class probabilities [proba_safe, proba_fraud]
                proba_fraud = float(self.model.predict_proba(X)[0][1])
                
                # Calculate risk score (0-100) based on fraud probability and key flags
                risk_score = round(proba_fraud * 100.0, 1)
                
                # Rug pull probability is highly correlated to liquidity locking
                liq_locked = features.get("liquidity_locked_pct", 0.0)
                rug_pull_prob = proba_fraud * (1.0 - (liq_locked / 100.0))
                
                return risk_score, round(rug_pull_prob, 2), round(proba_fraud, 2)
            except Exception as e:
                logger.error(f"ML Model: Error during model inference: {e}. Falling back to heuristics.")

        # Fallback Heuristic Risk Calculation
        return self._calculate_heuristic_risk(features)

    def _calculate_heuristic_risk(self, features: Dict[str, Any]) -> Tuple[float, float, float]:
        """Deterministic safety grading using security parameters."""
        risk_score = 0.0
        
        # 1. Verification status (verified = lower risk)
        is_verified = features.get("is_contract_verified", False)
        if not is_verified:
            risk_score += 25.0

        # 2. Liquidity locking (locked = safe)
        liq_locked = features.get("liquidity_locked_pct", 0.0)
        if liq_locked < 50.0:
            # Maximum 30 points penalty for unlocked liquidity
            risk_score += 30.0 * (1.0 - (liq_locked / 50.0))

        # 3. Creator holdings (developer balance = high risk if large)
        dev_holdings = features.get("developer_holdings_pct", 0.0)
        if dev_holdings > 20.0:
            risk_score += 20.0 * (min(dev_holdings, 100.0) / 100.0)

        # 4. Top holder concentration (concentrated = high risk)
        top_holders = features.get("top_holders_pct", 0.0)
        if top_holders > 50.0:
            risk_score += 15.0 * (min(top_holders, 100.0) / 100.0)

        # 5. Token age (newer = higher risk)
        age = features.get("token_age_days", 30)
        if age < 7:
            risk_score += 10.0

        # 6. Renounced ownership (not renounced = warning)
        is_renounced = features.get("is_renounced_ownership", False)
        if not is_renounced:
            risk_score += 5.0

        # Limit score range
        risk_score = min(max(round(risk_score, 1), 0.0), 100.0)
        
        # Calculate probabilities
        fraud_probability = round(risk_score / 100.0, 2)
        rug_pull_probability = round(fraud_probability * (1.0 - (liq_locked / 100.0)), 2)

        return risk_score, rug_pull_probability, fraud_probability

    def generate_ai_explanation(self, risk_score: float, features: Dict[str, Any]) -> Tuple[str, str]:
        """Create a text assessment summarizing the threat parameters and trading warnings."""
        recs = "Safe to trade. Standard trading risk rules apply."
        
        # Build warnings lists
        warnings = []
        if not features.get("is_contract_verified", False):
            warnings.append("The contract source code is unverified, meaning it cannot be publicly reviewed for backdoors.")
        
        liq = features.get("liquidity_locked_pct", 0.0)
        if liq < 50.0:
            warnings.append(f"Only {liq}% of token liquidity is locked, indicating a high risk that developers could pull liquidity pools.")
            
        dev = features.get("developer_holdings_pct", 0.0)
        if dev > 20.0:
            warnings.append(f"The creator wallet holds a massive supply percentage ({dev}%), presenting dumping risks.")
            
        is_ren = features.get("is_renounced_ownership", False)
        if not is_ren:
            warnings.append("Smart contract ownership has not been renounced, which allows active administration functions to modify parameters.")
            
        age = features.get("token_age_days", 30)
        if age < 7:
            warnings.append(f"This token is extremely new (created {age} days ago).")

        if risk_score >= 75.0:
            explanation = "CRITICAL RISK DETECTED: " + " ".join(warnings)
            recs = "DO NOT BUY. Avoid trading due to severe vulnerability configurations."
        elif risk_score >= 40.0:
            explanation = "MODERATE SUSPICIOUS FLAGS: " + " ".join(warnings)
            recs = "MONITOR CLOSELY. Limit exposure and inspect developer wallets before investing."
        else:
            explanation = "HEALTHY METRICS: The token matches safe configurations. " + ("Note: " + warnings[0] if len(warnings) > 0 else "No immediate contract bugs detected.")
            recs = "Safe to audit and monitor standard market cap growth."

        return explanation, recs

    def compute_xai_feature_contributions(self, features: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Calculate SHAP-style Explainable AI (XAI) mathematical risk point contributions."""
        contributions = []

        # 1. Liquidity Lock contribution
        liq = float(features.get("liquidity_locked_pct", 0.0))
        if liq < 50.0:
            impact = round(30.0 * (1.0 - (liq / 50.0)), 1)
            contributions.append({
                "feature": "Liquidity Pool Unlocked",
                "contribution": impact,
                "direction": "risk_increase",
                "detail": f"Only {liq}% of pool capital is locked in recognized vaults."
            })
        else:
            contributions.append({
                "feature": "Liquidity Pool Locked",
                "contribution": -15.0,
                "direction": "risk_decrease",
                "detail": f"{liq}% of liquidity is securely locked."
            })

        # 2. Contract verification
        is_ver = bool(features.get("is_contract_verified", False))
        if not is_ver:
            contributions.append({
                "feature": "Unverified Bytecode",
                "contribution": 25.0,
                "direction": "risk_increase",
                "detail": "Source code is closed-source; hidden mint/fee backdoors cannot be audited."
            })
        else:
            contributions.append({
                "feature": "Verified Public Source",
                "contribution": -10.0,
                "direction": "risk_decrease",
                "detail": "Transparent bytecode published on blockchain explorer."
            })

        # 3. Creator wallet holdings
        dev = float(features.get("developer_holdings_pct", 0.0))
        if dev > 15.0:
            impact = round(20.0 * (min(dev, 100.0) / 100.0), 1)
            contributions.append({
                "feature": "Creator Supply Exposure",
                "contribution": impact,
                "direction": "risk_increase",
                "detail": f"Developer wallet holds {dev}% of total supply."
            })
        else:
            contributions.append({
                "feature": "Low Creator Balance",
                "contribution": -5.0,
                "direction": "risk_decrease",
                "detail": f"Developer holds {dev}%, limiting exit dump capability."
            })

        # 4. Whale accumulation
        top10 = float(features.get("top_holders_pct", 0.0))
        if top10 > 45.0:
            impact = round(15.0 * (min(top10, 100.0) / 100.0), 1)
            contributions.append({
                "feature": "Top 10 Whale Concentration",
                "contribution": impact,
                "direction": "risk_increase",
                "detail": f"Whales accumulate {top10}% of circulating supply."
            })
        else:
            contributions.append({
                "feature": "Decentralized Distribution",
                "contribution": -5.0,
                "direction": "risk_decrease",
                "detail": f"Top 10 hold only {top10}%, preventing mass whale dumps."
            })

        # 5. Ownership status
        is_ren = bool(features.get("is_renounced_ownership", False))
        if not is_ren:
            contributions.append({
                "feature": "Active Admin Keys",
                "contribution": 8.0,
                "direction": "risk_increase",
                "detail": "Ownership not renounced; owner retains privilege to alter contract parameters."
            })
        else:
            contributions.append({
                "feature": "Renounced Ownership",
                "contribution": -5.0,
                "direction": "risk_decrease",
                "detail": "Contract owner functions permanently disabled."
            })

        # 6. Honeypot ratio
        bs_ratio = float(features.get("buy_sell_ratio", 1.0))
        if bs_ratio >= 4.0:
            contributions.append({
                "feature": "Honeypot Tax Imbalance",
                "contribution": 18.0,
                "direction": "risk_increase",
                "detail": f"Buy/Sell ratio is {bs_ratio}x (excessive buy transactions relative to sells)."
            })

        return sorted(contributions, key=lambda x: abs(x["contribution"]), reverse=True)

# Single engine instance
ml_engine = MLInferenceEngine()

