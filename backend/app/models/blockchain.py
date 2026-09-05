import uuid
from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime, ForeignKey, Text, func, UUID, JSON
from sqlalchemy.orm import relationship

from app.core.database import Base

class Token(Base):
    __tablename__ = "tokens"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    address = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=True)
    symbol = Column(String, nullable=True)
    decimals = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    analyses = relationship("TokenAnalysis", back_populates="token", cascade="all, delete-orphan")


class TokenAnalysis(Base):
    __tablename__ = "token_analyses"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    token_id = Column(UUID(as_uuid=True), ForeignKey("tokens.id", ondelete="CASCADE"), nullable=False)
    risk_score = Column(Float, nullable=False)  # 0 to 100
    rug_pull_probability = Column(Float, nullable=False)  # 0.0 to 1.0
    fraud_probability = Column(Float, nullable=False)  # 0.0 to 1.0
    liquidity_usd = Column(Float, nullable=True)
    volume_24h = Column(Float, nullable=True)
    holder_count = Column(Integer, nullable=True)
    developer_wallet = Column(String, nullable=True)
    is_contract_verified = Column(Boolean, default=False, nullable=False)
    check_details = Column(JSON, nullable=False)  # holds locks, top holders, developer holdings, buy/sell ratios, renounced status, etc.
    ai_explanation = Column(Text, nullable=True)
    recommendations = Column(Text, nullable=True)
    analyzed_by = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    token = relationship("Token", back_populates="analyses")
    analyzer = relationship("User", back_populates="token_analyses")


class Wallet(Base):
    __tablename__ = "wallets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    address = Column(String, unique=True, index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    analyses = relationship("WalletAnalysis", back_populates="wallet", cascade="all, delete-orphan")


class WalletAnalysis(Base):
    __tablename__ = "wallet_analyses"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    wallet_id = Column(UUID(as_uuid=True), ForeignKey("wallets.id", ondelete="CASCADE"), nullable=False)
    risk_score = Column(Float, nullable=False)  # 0 to 100
    wallet_age_days = Column(Integer, nullable=True)
    tx_count = Column(Integer, nullable=True)
    suspicious_tx_count = Column(Integer, nullable=True)
    behaviors = Column(JSON, nullable=False)  # holds transfer behavior flags, transfer frequencies, suspicious contracts interacted
    ai_recommendation = Column(Text, nullable=True)
    analyzed_by = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    wallet = relationship("Wallet", back_populates="analyses")
    analyzer = relationship("User", back_populates="wallet_analyses")


class FavoriteCoin(Base):
    __tablename__ = "favorite_coins"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    coin_id = Column(String, nullable=False)
    name = Column(String, nullable=False)
    symbol = Column(String, nullable=False)
    logo_url = Column(String, nullable=True)
    last_risk_score = Column(Float, default=0.0, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    user = relationship("User", back_populates="favorite_coins")


class RecentSearch(Base):
    __tablename__ = "recent_searches"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    query_term = Column(String, nullable=False)
    category = Column(String, nullable=False)  # "coin", "token", "wallet"
    target_id = Column(String, nullable=False)  # coin ID or address
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    user = relationship("User", back_populates="recent_searches")


class WatchlistAlert(Base):
    __tablename__ = "watchlist_alerts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    token_address = Column(String, nullable=False)
    token_name = Column(String, nullable=False)
    token_symbol = Column(String, nullable=False)
    old_risk_score = Column(Float, nullable=False)
    new_risk_score = Column(Float, nullable=False)
    score_delta = Column(Float, nullable=False)
    severity = Column(String, default="warning", nullable=False)  # "critical", "warning", "info"
    message = Column(String, nullable=False)
    is_read = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    user = relationship("User", backref="alerts")
