"""
Configuration settings for CMAS API
"""
from typing import List
from pydantic_settings import BaseSettings
from decouple import config


class Settings(BaseSettings):
    """Application settings"""
    
    # App Configuration
    APP_NAME: str = "CMAS API"
    VERSION: str = "1.0.0"
    DEBUG: bool = config("DEBUG", default=False, cast=bool)
    ENVIRONMENT: str = config("ENVIRONMENT", default="development")
    
    # Security
    SECRET_KEY: str = config("SECRET_KEY")
    ALGORITHM: str = config("ALGORITHM", default="HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = config("ACCESS_TOKEN_EXPIRE_MINUTES", default=30, cast=int)
    REFRESH_TOKEN_EXPIRE_DAYS: int = config("REFRESH_TOKEN_EXPIRE_DAYS", default=7, cast=int)
    
    # Database
    DATABASE_URL: str = config("DATABASE_URL")
    
    # CORS
    ALLOWED_HOSTS: List[str] = config(
        "ALLOWED_HOSTS", 
        default="http://localhost:3000,http://localhost:8081,exp://localhost:8081",
        cast=lambda v: [s.strip() for s in v.split(',')]
    )
    
    # OAuth Configuration
    GOOGLE_CLIENT_ID: str = config("GOOGLE_CLIENT_ID", default="")
    GOOGLE_CLIENT_SECRET: str = config("GOOGLE_CLIENT_SECRET", default="")
    FACEBOOK_APP_ID: str = config("FACEBOOK_APP_ID", default="")
    FACEBOOK_APP_SECRET: str = config("FACEBOOK_APP_SECRET", default="")
    APPLE_CLIENT_ID: str = config("APPLE_CLIENT_ID", default="")
    APPLE_TEAM_ID: str = config("APPLE_TEAM_ID", default="")
    APPLE_KEY_ID: str = config("APPLE_KEY_ID", default="")
    APPLE_PRIVATE_KEY_PATH: str = config("APPLE_PRIVATE_KEY_PATH", default="")
    
    # Email Configuration
    SMTP_SERVER: str = config("SMTP_SERVER", default="")
    SMTP_PORT: int = config("SMTP_PORT", default=587, cast=int)
    SMTP_USERNAME: str = config("SMTP_USERNAME", default="")
    SMTP_PASSWORD: str = config("SMTP_PASSWORD", default="")
    
    # Payment Gateway - Openpay
    OPENPAY_MERCHANT_ID: str = config("OPENPAY_MERCHANT_ID", default="")
    OPENPAY_PRIVATE_KEY: str = config("OPENPAY_PRIVATE_KEY", default="")
    OPENPAY_PUBLIC_KEY: str = config("OPENPAY_PUBLIC_KEY", default="")
    OPENPAY_PRODUCTION: bool = config("OPENPAY_PRODUCTION", default=False, cast=bool)
    OPENPAY_DEFAULT_CUSTOMER_ID: str = config("OPENPAY_DEFAULT_CUSTOMER_ID", default="")
    
    # Redis (optional)
    REDIS_URL: str = config("REDIS_URL", default="redis://localhost:6379/0")
    
    class Config:
        case_sensitive = True


# Create global settings instance
settings = Settings()