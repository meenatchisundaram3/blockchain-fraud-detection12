import logging
from sqlalchemy.orm import Session
import uuid

from app.core.config import settings
from app.core.database import SessionLocal, engine, Base
from app.core.security import get_password_hash
from app.models.user import User
from app.models.admin import SystemSettings
from app.models.blockchain import Token, TokenAnalysis, Wallet, WalletAnalysis

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("seed")

def seed_db(db: Session) -> None:
    # 1. Create default admin if not exists
    admin_email = "admin@frauddetect.ai"
    admin_user = db.query(User).filter(User.email == admin_email).first()
    production = settings.ENVIRONMENT.lower() == "production"
    admin_password = settings.ADMIN_BOOTSTRAP_PASSWORD
    if not production and not admin_password:
        admin_password = "admin1234"
    if admin_user is None and admin_password:
        logger.info("Creating default administrator user...")
        admin_user = User(
            email=admin_email,
            hashed_password=get_password_hash(admin_password),
            full_name="Platform Admin",
            role="admin",
            is_active=True
        )
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
    elif admin_user is not None:
        logger.info("Default administrator already exists.")

    # 2. Add default system settings if not exist
    default_settings = [
        {"key": "coingecko_api_enabled", "value": "true", "description": "Enable live CoinGecko API calls. If false, mock data is used."},
        {"key": "etherscan_api_enabled", "value": "false", "description": "Enable live Etherscan API calls. If false, mock data is used."},
        {"key": "min_risk_threshold", "value": "40", "description": "Risk score above which a contract is considered suspicious."},
        {"key": "rug_pull_threshold", "value": "75", "description": "Probability percentage above which a contract is flagged as high rug pull risk."},
        {"key": "ml_model_active_version", "value": "v1.0.0", "description": "Currently active version of the ML fraud detection model."}
    ]

    for setting_data in default_settings:
        setting = db.query(SystemSettings).filter(SystemSettings.key == setting_data["key"]).first()
        if not setting:
            logger.info(f"Seeding default setting: {setting_data['key']}...")
            setting = SystemSettings(
                key=setting_data["key"],
                value=setting_data["value"],
                description=setting_data["description"]
            )
            db.add(setting)
    db.commit()

    if production:
        return

    # 3. Create mock tokens and token analyses if empty
    if db.query(Token).count() == 0:
        logger.info("Seeding mock token analysis datasets...")
        
        # Token 1: SafeMoon v2 (Clean / Low Risk)
        token1 = Token(
            address="0x71C7656EC7ab88b098defB751B7401B5f6d8976F",
            name="SafeMoon v2",
            symbol="SFM",
            decimals=9
        )
        db.add(token1)
        db.commit()
        db.refresh(token1)

        analysis1 = TokenAnalysis(
            token_id=token1.id,
            risk_score=24.5,
            rug_pull_probability=0.12,
            fraud_probability=0.08,
            liquidity_usd=1200000.0,
            volume_24h=85000.0,
            holder_count=4500,
            developer_wallet="0x5a0b54d5dc17e0aadc383d2db43b0a0d3e029c4c",
            is_contract_verified=True,
            check_details={
                "liquidity_locked_pct": 95.0,
                "top_holders_pct": 18.5,
                "developer_holdings_pct": 4.2,
                "wallet_distribution_entropy": 8.4,
                "token_age_days": 120,
                "buy_sell_ratio": 1.15,
                "is_renounced_ownership": True
            },
            ai_explanation="The smart contract displays healthy decentralization. Creator ownership has been renounced, meaning the creator cannot modify the mint or fee structures. 95% of liquidity is locked in a secure locker for 12 months, which significantly limits immediate rug pull likelihood.",
            recommendations="Safe to trade. Monitor overall market liquidity and standard price action trends.",
            analyzed_by=admin_user.id
        )
        db.add(analysis1)

        # Token 2: RugDog Finance (High Risk)
        token2 = Token(
            address="0x2A65A42D1C1B3A06B92451C2C90312F6C7D1B903",
            name="RugDog Finance",
            symbol="RUGDOG",
            decimals=18
        )
        db.add(token2)
        db.commit()
        db.refresh(token2)

        analysis2 = TokenAnalysis(
            token_id=token2.id,
            risk_score=88.0,
            rug_pull_probability=0.92,
            fraud_probability=0.86,
            liquidity_usd=15000.0,
            volume_24h=140000.0,
            holder_count=210,
            developer_wallet="0x9965A42D1C1B3A06B92451C2C90312F6C7D1B904",
            is_contract_verified=False,
            check_details={
                "liquidity_locked_pct": 0.0,
                "top_holders_pct": 78.2,
                "developer_holdings_pct": 65.0,
                "wallet_distribution_entropy": 2.1,
                "token_age_days": 2,
                "buy_sell_ratio": 9.4,
                "is_renounced_ownership": False
            },
            ai_explanation="CRITICAL WARNING: The smart contract source code is unverified, indicating potential hidden backdoors. Zero liquidity is locked, meaning the developer can remove all trading capital instantly. The developer wallet holds 65% of the supply and the top 10 holders accumulate 78.2%, creating immediate dump danger.",
            recommendations="AVOID. High risk of immediate exit scam or honeypot restriction.",
            analyzed_by=admin_user.id
        )
        db.add(analysis2)
        db.commit()

    # 4. Create mock wallets and wallet analyses if empty
    if db.query(Wallet).count() == 0:
        logger.info("Seeding mock wallet auditing records...")
        
        wallet1 = Wallet(
            address="0x9965A42D1C1B3A06B92451C2C90312F6C7D1B904"
        )
        db.add(wallet1)
        db.commit()
        db.refresh(wallet1)

        w_analysis1 = WalletAnalysis(
            wallet_id=wallet1.id,
            risk_score=72.0,
            wallet_age_days=15,
            tx_count=450,
            suspicious_tx_count=32,
            behaviors={
                "cyclic_transfers": True,
                "high_tx_frequency": True,
                "blacklist_interactions": True,
                "funding_origin": "Tornado Cash Mixer"
            },
            ai_recommendation="SUSPICIOUS BEHAVIOR: Wallet displays rapid transaction frequency indicating bot activity or wash trading. Funded directly via Tornado Cash mixer which obscures source funds. Interacts heavily with unverified high-risk token contracts. Monitor closely.",
            analyzed_by=admin_user.id
        )
        db.add(w_analysis1)
        db.commit()

    logger.info("Database seeding completed successfully.")

def main() -> None:
    db = SessionLocal()
    try:
        seed_db(db)
    except Exception as e:
        logger.error(f"Error seeding database: {e}", exc_info=True)
    finally:
        db.close()

if __name__ == "__main__":
    main()
