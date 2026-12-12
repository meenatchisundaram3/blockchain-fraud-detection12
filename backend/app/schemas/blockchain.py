from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Dict, Any
from uuid import UUID
from datetime import datetime

# Token Schemas
class TokenAnalysisRequest(BaseModel):
    address: str = Field(..., description="Smart contract address to audit (Ethereum / BSC format).")

class TokenResponse(BaseModel):
    id: UUID
    address: str
    name: Optional[str] = None
    symbol: Optional[str] = None
    decimals: Optional[int] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class TokenAnalysisResponse(BaseModel):
    id: UUID
    token: TokenResponse
    risk_score: float
    rug_pull_probability: float
    fraud_probability: float
    liquidity_usd: Optional[float] = None
    volume_24h: Optional[float] = None
    holder_count: Optional[int] = None
    developer_wallet: Optional[str] = None
    is_contract_verified: bool
    check_details: Dict[str, Any]
    ai_explanation: Optional[str] = None
    recommendations: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

# Wallet Schemas
class WalletAnalysisRequest(BaseModel):
    address: str = Field(..., description="Crypto wallet address to audit.")

class WalletResponse(BaseModel):
    id: UUID
    address: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class WalletAnalysisResponse(BaseModel):
    id: UUID
    wallet: WalletResponse
    risk_score: float
    wallet_age_days: Optional[int] = None
    tx_count: Optional[int] = None
    suspicious_tx_count: Optional[int] = None
    behaviors: Dict[str, Any]
    ai_recommendation: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
