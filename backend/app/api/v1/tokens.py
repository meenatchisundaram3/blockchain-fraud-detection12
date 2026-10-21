import re
import uuid
from typing import Any, List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Request, BackgroundTasks
from sqlalchemy.orm import Session

from app.api import deps
from app.core.database import get_db
from app.models.user import User
from app.models.blockchain import Token, TokenAnalysis
from app.models.task import AuditTask
from app.models.admin import SystemSettings
from app.models.report import Report
from app.schemas.blockchain import TokenAnalysisRequest, TokenAnalysisResponse
from app.schemas.task import TaskSubmitResponse
from app.blockchain.etherscan import EtherscanClient
from app.blockchain.coingecko import CoinGeckoClient
from app.blockchain.rpc import EthereumRPCClient
from app.ml.model import ml_engine
from app.utils.audit import log_action
from app.core.worker import process_token_audit_task

router = APIRouter()

# Regular expression to validate standard EVM contract addresses (42-character hex)
EVM_ADDRESS_REGEX = re.compile(r"^0x[a-fA-F0-9]{40}$")

@router.post("/analyze-async", response_model=TaskSubmitResponse, status_code=status.HTTP_202_ACCEPTED)
def analyze_token_async(
    *,
    background_tasks: BackgroundTasks,
    payload: TokenAnalysisRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(deps.get_current_active_user)
) -> Any:
    """Queue an asynchronous background token audit (HTTP 202 Accepted)."""
    address = payload.address.strip()
    if not EVM_ADDRESS_REGEX.match(address):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid smart contract address format. Must be a 42-character hexadecimal string starting with '0x'."
        )

    task_id = f"task_{uuid.uuid4().hex[:12]}"
    task = AuditTask(
        task_id=task_id,
        user_id=current_user.id,
        task_type="token_audit",
        target_address=address,
        status="PENDING",
        progress=0
    )
    db.add(task)
    db.commit()

    background_tasks.add_task(process_token_audit_task, task_id, address, current_user.id)

    return {
        "task_id": task_id,
        "status": "PENDING",
        "task_type": "token_audit",
        "target_address": address,
        "poll_url": f"/api/v1/tasks/{task_id}/status",
        "message": "Token audit job queued successfully. Poll the poll_url for progress."
    }

@router.post("/analyze", response_model=TokenAnalysisResponse, status_code=status.HTTP_200_OK)
def analyze_token(
    *,
    db: Session = Depends(get_db),
    payload: TokenAnalysisRequest,
    current_user: User = Depends(deps.get_current_active_user),
    request: Request
) -> Any:
    """Analyze a smart contract address for fraud, honeypots, and rug pull risks."""
    address = payload.address.strip()
    
    # 1. Validate EVM address format
    if not EVM_ADDRESS_REGEX.match(address):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid smart contract address format. Must be a 42-character hexadecimal string starting with '0x'."
        )

    # 2. Check system configurations for APIs
    es_enabled_setting = db.query(SystemSettings).filter(SystemSettings.key == "etherscan_api_enabled").first()
    cg_enabled_setting = db.query(SystemSettings).filter(SystemSettings.key == "coingecko_api_enabled").first()
    
    es_enabled = es_enabled_setting.value.lower() == "true" if es_enabled_setting else False
    cg_enabled = cg_enabled_setting.value.lower() == "true" if cg_enabled_setting else False

    # 3. Initialize clients
    es_client = EtherscanClient(enabled=es_enabled)
    cg_client = CoinGeckoClient(enabled=cg_enabled)
    rpc_client = EthereumRPCClient()

    # Verify if address has compiled bytecode deployed on-chain
    is_contract, deployed_chain = rpc_client.check_is_contract_deployed(address)

    # 4. Fetch market metadata from multi-chain CoinGecko / DEX resolution
    market_data = cg_client.get_token_market_data(address)

    token = db.query(Token).filter(Token.address == address).first()
    if not token:
        token = Token(
            address=address,
            name=market_data["name"],
            symbol=market_data["symbol"],
            decimals=market_data["decimals"]
        )
        db.add(token)
        db.commit()
        db.refresh(token)
    else:
        # Update existing token if metadata improved from mock/placeholder
        if token.name != market_data["name"] or token.symbol != market_data["symbol"]:
            token.name = market_data["name"]
            token.symbol = market_data["symbol"]
            token.decimals = market_data["decimals"]
            db.commit()
            db.refresh(token)
    contract_data = es_client.get_contract_details(address)
    is_verified = es_client.is_contract_verified(address)

    # 5. Build features payload for ML prediction
    features = {
        "liquidity_locked_pct": contract_data["liquidity_locked_pct"],
        "top_holders_pct": contract_data["top_holders_pct"],
        "developer_holdings_pct": contract_data["developer_holdings_pct"],
        "wallet_distribution_entropy": contract_data["wallet_distribution_entropy"],
        "token_age_days": contract_data["token_age_days"],
        "trading_volume_24h": market_data["volume_24h"],
        "buy_sell_ratio": contract_data["buy_sell_ratio"],
        "is_contract_verified": is_verified,
        "tx_count_24h": contract_data["tx_count_24h"],
        "is_renounced_ownership": contract_data["is_renounced_ownership"],
        "transfer_tax_pct": contract_data.get("transfer_tax_pct", 0.0),
        "is_proxy_contract": contract_data.get("is_proxy_contract", False),
        "honeypot_flag": contract_data.get("honeypot_flag", False)
    }

    # 6. Perform risk index scoring & Explainable AI contributions
    from app.ml.authenticity import authenticity_engine

    multi_model_analysis = ml_engine.predict_multi_model_analysis(features)
    authenticity_data = authenticity_engine.analyze_authenticity(
        token_address=address,
        token_name=token.name or market_data.get("name", "Unknown Token"),
        token_symbol=token.symbol or market_data.get("symbol", "TOKEN"),
        features=features
    )

    risk_score, rug_pull_prob, fraud_prob = ml_engine.predict_token_risk(features)

    # If identified as Counterfeit Imposter, enforce critical risk score
    if authenticity_data.get("is_counterfeit"):
        risk_score = max(risk_score, 99.0)
        fraud_prob = 0.99
        rug_pull_prob = 0.99
    elif multi_model_analysis and "consensus" in multi_model_analysis:
        # Calibrate risk score with ensemble consensus
        ens_score = multi_model_analysis["consensus"]["ensemble_risk_score"]
        risk_score = round((risk_score * 0.6) + (ens_score * 0.4), 1)

    explanation, recommendations = ml_engine.generate_ai_explanation(risk_score, features)
    xai_contributions = ml_engine.compute_xai_feature_contributions(features)

    check_details_payload = {
        **features,
        "is_contract_bytecode_detected": is_contract,
        "deployed_chain": deployed_chain or market_data.get("platform", "ethereum"),
        "xai_contributions": xai_contributions,
        "multi_model_analysis": multi_model_analysis,
        "authenticity_verification": authenticity_data,
        "platform": market_data.get("platform", "ethereum")
    }

    # 7. Write TokenAnalysis record
    analysis = TokenAnalysis(
        token_id=token.id,
        risk_score=risk_score,
        rug_pull_probability=rug_pull_prob,
        fraud_probability=fraud_prob,
        liquidity_usd=market_data["liquidity_usd"],
        volume_24h=market_data["volume_24h"],
        holder_count=market_data["holder_count"],
        developer_wallet=contract_data["developer_wallet"],
        is_contract_verified=is_verified,
        check_details=check_details_payload,
        ai_explanation=explanation,
        recommendations=recommendations,
        analyzed_by=current_user.id
    )
    db.add(analysis)
    db.commit()
    db.refresh(analysis)

    # 8. Create associated PDF/CSV placeholder report
    report = Report(
        user_id=current_user.id,
        type="token",
        target_address=address,
        risk_score=risk_score,
        file_path_pdf=None, # PDF/CSV generation will be handled in Reports module
        file_path_csv=None
    )
    db.add(report)
    db.commit()

    # 9. Audit event log
    log_action(
        db,
        action="token_audit",
        details=f"Audited token {token.symbol} at {address}. Risk Score: {risk_score}",
        user_id=current_user.id,
        ip_address=request.client.host if request.client else None
    )

    return analysis

@router.get("/history", response_model=List[TokenAnalysisResponse])
def get_tokens_audit_history(
    page: Optional[int] = None,
    limit: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(deps.get_current_active_user)
) -> Any:
    """Retrieve historical audits run by the authenticated current user."""
    query = db.query(TokenAnalysis).filter(TokenAnalysis.analyzed_by == current_user.id).order_by(TokenAnalysis.created_at.desc())
    if page is not None and limit is not None:
        query = query.offset((max(1, page) - 1) * limit).limit(limit)
    elif limit is not None:
        query = query.limit(limit)
    return query.all()
