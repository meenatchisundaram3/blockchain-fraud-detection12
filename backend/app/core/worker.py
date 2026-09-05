import logging
import uuid
from datetime import datetime, timezone
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models.task import AuditTask
from app.models.blockchain import Token, TokenAnalysis, Wallet, WalletAnalysis
from app.models.report import Report
from app.blockchain.etherscan import EtherscanClient
from app.blockchain.coingecko import CoinGeckoClient
from app.blockchain.rpc import EthereumRPCClient
from app.ml.model import ml_engine

logger = logging.getLogger("core.worker")

def process_token_audit_task(task_id: str, address: str, user_id: uuid.UUID) -> None:
    """Execute deep token forensic scan asynchronously."""
    db: Session = SessionLocal()
    try:
        task = db.query(AuditTask).filter(AuditTask.task_id == task_id).first()
        if not task:
            return

        task.status = "PROCESSING"
        task.progress = 25
        db.commit()

        # 1. Fetch metadata and check bytecode
        rpc_client = EthereumRPCClient()
        is_contract, deployed_chain = rpc_client.check_is_contract_deployed(address)

        task.progress = 50
        db.commit()

        cg_client = CoinGeckoClient(enabled=False)
        es_client = EtherscanClient(enabled=False)

        market_data = cg_client.get_token_market_data(address)
        contract_data = es_client.get_contract_details(address)
        is_verified = es_client.is_contract_verified(address)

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

        task.progress = 75
        db.commit()

        # 2. Build feature vector & predict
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

        risk_score, rug_pull_prob, fraud_prob = ml_engine.predict_token_risk(features)
        explanation, recommendations = ml_engine.generate_ai_explanation(risk_score, features)
        xai_contributions = ml_engine.compute_xai_feature_contributions(features)

        # 3. Store analysis record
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
            is_honeypot=features["honeypot_flag"],
            buy_tax=features["transfer_tax_pct"],
            sell_tax=features["transfer_tax_pct"],
            check_details={
                **features,
                "is_contract_bytecode_detected": is_contract,
                "deployed_chain": deployed_chain or "Multi-Chain EVM",
                "xai_contributions": xai_contributions
            },
            ai_explanation=explanation,
            recommendations=recommendations,
            analyzed_by=user_id
        )
        db.add(analysis)

        # Store report placeholder
        report = Report(
            user_id=user_id,
            type="token",
            target_address=address,
            risk_score=risk_score
        )
        db.add(report)

        # 4. Finalize task
        task.status = "SUCCESS"
        task.progress = 100
        task.completed_at = datetime.now(timezone.utc)
        task.result = {
            "token_name": token.name,
            "token_symbol": token.symbol,
            "address": address,
            "risk_score": risk_score,
            "rug_pull_probability": rug_pull_prob,
            "fraud_probability": fraud_prob,
            "ai_explanation": explanation,
            "recommendations": recommendations
        }
        db.commit()
        logger.info(f"Asynchronous Token Audit Task {task_id} completed successfully.")

    except Exception as e:
        logger.error(f"Error in token audit task {task_id}: {str(e)}")
        if task:
            task.status = "FAILURE"
            task.error_message = str(e)
            task.completed_at = datetime.now(timezone.utc)
            db.commit()
    finally:
        db.close()

def process_wallet_audit_task(task_id: str, address: str, user_id: uuid.UUID) -> None:
    """Execute deep wallet forensic scan asynchronously."""
    db: Session = SessionLocal()
    try:
        task = db.query(AuditTask).filter(AuditTask.task_id == task_id).first()
        if not task:
            return

        task.status = "PROCESSING"
        task.progress = 30
        db.commit()

        # 1. Resolve or create wallet record
        wallet = db.query(Wallet).filter(Wallet.address == address).first()
        if not wallet:
            wallet = Wallet(address=address)
            db.add(wallet)
            db.commit()
            db.refresh(wallet)

        task.progress = 60
        db.commit()

        # 2. Perform audit
        from app.api.v1.wallets import perform_wallet_behavior_audit
        audit_results = perform_wallet_behavior_audit(address)

        # 3. Store analysis
        analysis = WalletAnalysis(
            wallet_id=wallet.id,
            risk_score=audit_results["risk_score"],
            wallet_age_days=audit_results["wallet_age_days"],
            tx_count=audit_results["tx_count"],
            suspicious_tx_count=audit_results["suspicious_tx_count"],
            behaviors=audit_results["behaviors"],
            ai_recommendation=audit_results["ai_recommendation"],
            analyzed_by=user_id
        )
        db.add(analysis)

        report = Report(
            user_id=user_id,
            type="wallet",
            target_address=address,
            risk_score=audit_results["risk_score"]
        )
        db.add(report)

        # 4. Finalize task
        task.status = "SUCCESS"
        task.progress = 100
        task.completed_at = datetime.now(timezone.utc)
        task.result = {
            "address": address,
            "risk_score": audit_results["risk_score"],
            "wallet_age_days": audit_results["wallet_age_days"],
            "tx_count": audit_results["tx_count"],
            "behaviors": audit_results["behaviors"],
            "ai_recommendation": audit_results["ai_recommendation"]
        }
        db.commit()
        logger.info(f"Asynchronous Wallet Audit Task {task_id} completed successfully.")

    except Exception as e:
        logger.error(f"Error in wallet audit task {task_id}: {str(e)}")
        if task:
            task.status = "FAILURE"
            task.error_message = str(e)
            task.completed_at = datetime.now(timezone.utc)
            db.commit()
    finally:
        db.close()
