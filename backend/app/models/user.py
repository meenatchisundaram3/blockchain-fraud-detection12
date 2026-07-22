import uuid
from sqlalchemy import Column, String, Boolean, DateTime, func, UUID
from sqlalchemy.orm import relationship

from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=True)
    role = Column(String, default="user", nullable=False)  # "admin" or "user"
    is_active = Column(Boolean, default=True, nullable=False)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    token_analyses = relationship("TokenAnalysis", back_populates="analyzer")
    wallet_analyses = relationship("WalletAnalysis", back_populates="analyzer")
    reports = relationship("Report", back_populates="user")
    audit_logs = relationship("AuditLog", back_populates="user")
    favorite_coins = relationship("FavoriteCoin", back_populates="user", cascade="all, delete-orphan")
    recent_searches = relationship("RecentSearch", back_populates="user", cascade="all, delete-orphan")
