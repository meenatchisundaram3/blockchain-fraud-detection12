import pytest
from app.ml.model import ml_engine, FEATURE_NAMES

def test_ml_features_definition():
    assert len(FEATURE_NAMES) == 13
    assert "liquidity_locked_pct" in FEATURE_NAMES
    assert "top_holders_pct" in FEATURE_NAMES
    assert "is_contract_verified" in FEATURE_NAMES
    assert "transfer_tax_pct" in FEATURE_NAMES
    assert "is_proxy_contract" in FEATURE_NAMES
    assert "honeypot_flag" in FEATURE_NAMES

def test_inference_engine_prediction_ranges():
    # Test safe features
    safe_features = {
        "liquidity_locked_pct": 98.0,
        "top_holders_pct": 12.0,
        "developer_holdings_pct": 2.0,
        "wallet_distribution_entropy": 9.2,
        "token_age_days": 180,
        "trading_volume_24h": 50000.0,
        "buy_sell_ratio": 1.1,
        "is_contract_verified": True,
        "tx_count_24h": 1200,
        "is_renounced_ownership": True
    }
    
    score, rug_prob, fraud_prob = ml_engine.predict_token_risk(safe_features)
    assert 0.0 <= score <= 100.0
    assert 0.0 <= rug_prob <= 1.0
    assert 0.0 <= fraud_prob <= 1.0
    
    # Clean profiles should result in low risk scores
    # Since LogisticRegression is fitted on a dataset where these are highly safe, it will predict low fraud probability
    assert score < 40.0

    # Test high-risk features
    danger_features = {
        "liquidity_locked_pct": 0.0,
        "top_holders_pct": 95.0,
        "developer_holdings_pct": 85.0,
        "wallet_distribution_entropy": 1.5,
        "token_age_days": 2,
        "trading_volume_24h": 1500.0,
        "buy_sell_ratio": 95.0,
        "is_contract_verified": False,
        "tx_count_24h": 15,
        "is_renounced_ownership": False
    }
    
    score_d, rug_prob_d, fraud_prob_d = ml_engine.predict_token_risk(danger_features)
    assert 0.0 <= score_d <= 100.0
    assert 0.0 <= rug_prob_d <= 1.0
    assert 0.0 <= fraud_prob_d <= 1.0
    
    assert score_d > 60.0

def test_inference_engine_explanations():
    features = {
        "liquidity_locked_pct": 10.0,
        "top_holders_pct": 80.0,
        "developer_holdings_pct": 60.0,
        "is_contract_verified": False,
        "is_renounced_ownership": False,
        "token_age_days": 3
    }
    
    explanation, recs = ml_engine.generate_ai_explanation(82.0, features)
    assert isinstance(explanation, str)
    assert isinstance(recs, str)
    assert "Aegis AI" in explanation or "CODE UNVERIFIED" in explanation
    assert "CRITICAL HAZARD WARNING" in recs or "Avoid" in recs
