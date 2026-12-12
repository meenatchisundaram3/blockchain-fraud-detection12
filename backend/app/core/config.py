import json
import secrets
import logging
from typing import Annotated, List
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict
from pydantic import Field, field_validator

logger = logging.getLogger("core.config")

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Blockchain Fraud & Rug Pull Detection Platform"
    API_V1_STR: str = "/api/v1"
    
    # Security
    SECRET_KEY: str = Field(default="")
    ADMIN_BOOTSTRAP_PASSWORD: str = Field(default="")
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
    BACKEND_CORS_ORIGINS: Annotated[List[str], NoDecode] = ["http://localhost:5173", "http://127.0.0.1:5173", "http://localhost:3000"]

    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod
    def parse_cors_origins(cls, value):
        if isinstance(value, str):
            if value.lstrip().startswith("["):
                return json.loads(value)
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        return value

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()

# Validate and secure SECRET_KEY on startup
if not settings.SECRET_KEY.strip() or settings.SECRET_KEY.lower().startswith(("change_me", "replace_with_")):
    if settings.ENVIRONMENT.lower() == "production":
        raise ValueError("CRITICAL SECURITY ERROR: SECRET_KEY must be set in .env for production deployment!")
    else:
        # Generate a secure random token for development session if not explicitly provided
        settings.SECRET_KEY = secrets.token_urlsafe(32)
        logger.info("Security Config: Default secret key detected. Generated dynamic secure session key for development.")
