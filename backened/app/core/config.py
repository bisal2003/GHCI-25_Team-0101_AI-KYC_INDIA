"""
AI-KYC India - Core Configuration
"""

from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""
    
    # Server
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    DEBUG: bool = True
    ENVIRONMENT: str = "development"
    
    # Database
    DATABASE_URL: str = "postgresql://postgres:password@localhost:5432/kyc_db"
    DB_POOL_SIZE: int = 20
    DB_MAX_OVERFLOW: int = 0
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    REDIS_FRAUD_DB: int = 1
    
    # Celery
    CELERY_BROKER_URL: str = "redis://localhost:6379/2"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/3"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Google Maps API
    GOOGLE_MAPS_API_KEY: str = ""
    
    # AI Models
    SPACY_MODEL: str = "en_core_web_sm"
    TESSERACT_CMD: str = "/usr/bin/tesseract"
    
    # Bio-Liveness Thresholds
    RPPG_MIN_BPM: int = 45
    RPPG_MAX_BPM: int = 180
    FLASH_CORRELATION_THRESHOLD: float = 0.85
    
    # Fraud Detection
    MAX_REQUESTS_PER_HOUR: int = 100
    DUPLICATE_ID_THRESHOLD: int = 3
    
    # File Upload
    MAX_FILE_SIZE_MB: int = 10
    ALLOWED_EXTENSIONS: List[str] = ["jpg", "jpeg", "png", "pdf"]
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:5173", "http://localhost:3000"]
    
    # Blockchain Audit
    ENABLE_BLOCKCHAIN_AUDIT: bool = True
    
    # Logging
    LOG_LEVEL: str = "INFO"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
