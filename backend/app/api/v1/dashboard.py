from typing import Any, List, Dict
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.api import deps
from app.core.database import get_db
from app.models.user import User
from app.models.blockchain import Token, TokenAnalysis, Wallet, WalletAnalysis
from app.models.report import Report
from app.models.admin import SystemSettings

router = APIRouter()

@router.get("/stats")
def get_dashboard_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(deps.get_current_active_user)
) -> Dict[str, Any]:
    """Retrieve aggregate platform metrics for tokens, wallets, threats, and reports."""
    # 1. Fetch counts
    tokens_count = db.query(Token).count()
    wallets_count = db.query(Wallet).count()
    reports_count = db.query(Report).filter(Report.user_id == current_user.id).count()
    
    # Read custom threshold from system settings or default to 40
    threshold_setting = db.query(SystemSettings).filter(SystemSettings.key == "min_risk_threshold").first()
    threshold = float(threshold_setting.value) if threshold_setting else 40.0
    
    # 2. Count threats (risk_score > threshold)
    token_threats = db.query(TokenAnalysis).filter(TokenAnalysis.risk_score >= threshold).count()
    wallet_threats = db.query(WalletAnalysis).filter(WalletAnalysis.risk_score >= threshold).count()
    threats_count = token_threats + wallet_threats

    # 3. Calculate average risk score
    avg_token_score = db.query(func.avg(TokenAnalysis.risk_score)).scalar() or 0.0
    avg_wallet_score = db.query(func.avg(WalletAnalysis.risk_score)).scalar() or 0.0
    avg_score = round((avg_token_score + avg_wallet_score) / 2 if (avg_token_score and avg_wallet_score) else (avg_token_score or avg_wallet_score), 1)

    return {
        "tokens_count": tokens_count,
        "wallets_count": wallets_count,
        "threats_count": threats_count,
        "reports_count": reports_count,
        "avg_risk_score": avg_score
    }

@router.get("/risk-distribution")
def get_risk_distribution(
    db: Session = Depends(get_db),
    current_user: User = Depends(deps.get_current_active_user)
) -> List[Dict[str, Any]]:
    """Retrieve aggregate risk categorizations for charts."""
    # Read thresholds
    min_threshold_setting = db.query(SystemSettings).filter(SystemSettings.key == "min_risk_threshold").first()
    max_threshold_setting = db.query(SystemSettings).filter(SystemSettings.key == "rug_pull_threshold").first()
    
    min_t = float(min_threshold_setting.value) if min_threshold_setting else 40.0
    max_t = float(max_threshold_setting.value) if max_threshold_setting else 75.0

    # Token risk buckets
    t_low = db.query(TokenAnalysis).filter(TokenAnalysis.risk_score < min_t).count()
    t_med = db.query(TokenAnalysis).filter(TokenAnalysis.risk_score >= min_t, TokenAnalysis.risk_score < max_t).count()
    t_high = db.query(TokenAnalysis).filter(TokenAnalysis.risk_score >= max_t).count()

    # Wallet risk buckets
    w_low = db.query(WalletAnalysis).filter(WalletAnalysis.risk_score < min_t).count()
    w_med = db.query(WalletAnalysis).filter(WalletAnalysis.risk_score >= min_t, WalletAnalysis.risk_score < max_t).count()
    w_high = db.query(WalletAnalysis).filter(WalletAnalysis.risk_score >= max_t).count()

    return [
        {"category": "Low Risk", "tokens": t_low, "wallets": w_low, "total": t_low + w_low},
        {"category": "Suspicious", "tokens": t_med, "wallets": w_med, "total": t_med + w_med},
        {"category": "High Risk", "tokens": t_high, "wallets": w_high, "total": t_high + w_high},
    ]

@router.get("/recent-activity")
def get_recent_activity(
    db: Session = Depends(get_db),
    current_user: User = Depends(deps.get_current_active_user)
) -> List[Dict[str, Any]]:
    """Retrieve details of the 5 most recent audits across tokens and wallets."""
    recent_scans = []

    # Get recent token scans
    token_scans = db.query(TokenAnalysis).order_by(TokenAnalysis.created_at.desc()).limit(5).all()
    for ts in token_scans:
        recent_scans.append({
            "id": str(ts.id),
            "address": ts.token.address,
            "name": ts.token.name or ts.token.symbol or "Unknown Token",
            "type": "Token",
            "score": int(ts.risk_score),
            "created_at": ts.created_at.isoformat()
        })

    # Get recent wallet scans
    wallet_scans = db.query(WalletAnalysis).order_by(WalletAnalysis.created_at.desc()).limit(5).all()
    for ws in wallet_scans:
        recent_scans.append({
            "id": str(ws.id),
            "address": ws.wallet.address,
            "name": f"Wallet Scan ({ws.wallet.address[:6]}...{ws.wallet.address[-4:]})",
            "type": "Wallet",
            "score": int(ws.risk_score),
            "created_at": ws.created_at.isoformat()
        })

    # Sort combined activities by created_at desc and limit to 5
    recent_scans.sort(key=lambda x: x["created_at"], reverse=True)
    return recent_scans[:5]
