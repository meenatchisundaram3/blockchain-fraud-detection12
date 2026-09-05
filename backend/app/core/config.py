import secrets
import logging
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

logger = logging.getLogger("core.config")

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Blockchain Fraud & Rug Pull Detection Platform"
    API_V1_STR: str = "/api/v1"
    
    # Security
    SECRET_KEY: str = Field(default="")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60  # 1 hour
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7  # 7 days
    
    # Database
    DATABASE_URL: str = Field(default="sqlite:///./blockchain_fraud_detection.db")
    
    # Blockchain APIs
    ETHERSCAN_API_KEY: str = Field(default="")
    COINGECKO_API_KEY: str = Field(default="")
    COINRANKING_API_KEY: str = Field(default="")
    
    # Environments: development, production, testing
    ENVIRONMENT: str = "development"
    
    # CORS Origins (can be comma-separated string in env)
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:5173", "http://127.0.0.1:5173", "http://localhost:3000"]

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()

# Validate and secure SECRET_KEY on startup
if not settings.SECRET_KEY or "CHANGE_ME" in settings.SECRET_KEY:
    if settings.ENVIRONMENT.lower() == "production":
        raise ValueError("CRITICAL SECURITY ERROR: SECRET_KEY must be set in .env for production deployment!")
    else:
        # Generate a secure random token for development session if not explicitly provided
        settings.SECRET_KEY = secrets.token_urlsafe(32)
        logger.info("Security Config: Default secret key detected. Generated dynamic secure session key for development.")
