import uuid
from typing import Any, List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query, Request
from sqlalchemy.orm import Session

from app.api import deps
from app.core.database import get_db
from app.models.user import User
from app.models.blockchain import FavoriteCoin, WatchlistAlert, Token, TokenAnalysis
from app.schemas.alert import AlertResponse, AlertListResponse, AlertScanResponse
from app.ml.model import ml_engine
from app.blockchain.etherscan import EtherscanClient
from app.blockchain.coingecko import CoinGeckoClient
from app.core.limiter import limiter

router = APIRouter()

@router.get("", response_model=AlertListResponse)
def get_user_alerts(
    unread_only: bool = Query(False, description="Filter for unread alerts only."),
    db: Session = Depends(get_db),
    current_user: User = Depends(deps.get_current_active_user)
) -> Any:
    """Retrieve in-app security alerts for favorited tokens in user's watchlist."""
    query = db.query(WatchlistAlert).filter(WatchlistAlert.user_id == current_user.id)
    if unread_only:
        query = query.filter(WatchlistAlert.is_read == False)
    
    alerts = query.order_by(WatchlistAlert.created_at.desc()).all()
    unread_count = db.query(WatchlistAlert).filter(
        WatchlistAlert.user_id == current_user.id,
        WatchlistAlert.is_read == False
    ).count()

    return {
        "unread_count": unread_count,
        "total_count": len(alerts),
        "items": alerts
    }

@router.post("/{alert_id}/read", response_model=AlertResponse)
def mark_alert_as_read(
    alert_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(deps.get_current_active_user)
) -> Any:
    """Mark a specific watchlist alert as acknowledged/read."""
    try:
        uuid_id = uuid.UUID(alert_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid alert UUID format."
        )

    alert = db.query(WatchlistAlert).filter(
        WatchlistAlert.id == uuid_id,
        WatchlistAlert.user_id == current_user.id
    ).first()

    if not alert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alert notification not found."
        )

    alert.is_read = True
    db.commit()
    db.refresh(alert)
    return alert

@router.post("/read-all")
def mark_all_alerts_read(
    db: Session = Depends(get_db),
    current_user: User = Depends(deps.get_current_active_user)
) -> Any:
    """Mark all active watchlist alerts as read for the current user."""
    updated_count = db.query(WatchlistAlert).filter(
        WatchlistAlert.user_id == current_user.id,
        WatchlistAlert.is_read == False
    ).update({"is_read": True})
    
    db.commit()
    return {"detail": f"Marked {updated_count} alerts as read."}

@router.post("/scan", response_model=AlertScanResponse)
@limiter.limit("20/minute")
def scan_watchlist_tokens(
    db: Session = Depends(get_db),
    current_user: User = Depends(deps.get_current_active_user),
    request: Request = None
) -> Any:
    """
    Re-scan all favorited tokens in user's watchlist.
    Generates high-priority alerts for any token whose risk score changes by >= 15 points.
    """
    favorites = db.query(FavoriteCoin).filter(FavoriteCoin.user_id == current_user.id).all()
    if not favorites:
        return {
            "scanned_count": 0,
            "alerts_generated": 0,
            "details": []
        }

    es_client = EtherscanClient(enabled=False)
    new_alerts = []

    for fav in favorites:
        # Check if favorite matches a deployed Token or simulated evaluation
        token = db.query(Token).filter(Token.address == fav.coin_id).first()
        old_score = fav.last_risk_score or 0.0

        if token:
            # Check latest analysis
            latest_analysis = db.query(TokenAnalysis).filter(
                TokenAnalysis.token_id == token.id
            ).order_by(TokenAnalysis.created_at.desc()).first()

            if latest_analysis:
                new_score = latest_analysis.risk_score
            else:
                contract_data = es_client.get_contract_details(fav.coin_id)
                new_score, _, _ = ml_engine.predict_token_risk(contract_data)
        else:
            # Evaluate using simulated features for watched coin
            contract_data = es_client.get_contract_details(fav.coin_id)
            new_score, _, _ = ml_engine.predict_token_risk(contract_data)

        score_delta = round(new_score - old_score, 1)

        # Trigger alert if delta >= 15.0 or if first baseline is critical (>= 75.0)
        if abs(score_delta) >= 15.0 or (old_score == 0.0 and new_score >= 75.0):
            severity = "critical" if new_score >= 75.0 else ("warning" if new_score >= 40.0 else "info")
            direction = "surged" if score_delta > 0 else "decreased"
            
            message = (
                f"Risk score for {fav.name} ({fav.symbol}) {direction} by {abs(score_delta):.1f} pts "
                f"(New Risk Score: {new_score:.1f}/100 - Severity: {severity.upper()})."
            )

            alert = WatchlistAlert(
                user_id=current_user.id,
                token_address=fav.coin_id,
                token_name=fav.name,
                token_symbol=fav.symbol,
                old_risk_score=old_score,
                new_risk_score=new_score,
                score_delta=score_delta,
                severity=severity,
                message=message,
                is_read=False
            )
            db.add(alert)
            new_alerts.append(alert)
            fav.last_risk_score = new_score

    db.commit()
    for a in new_alerts:
        db.refresh(a)

    return {
        "scanned_count": len(favorites),
        "alerts_generated": len(new_alerts),
        "details": new_alerts
    }
