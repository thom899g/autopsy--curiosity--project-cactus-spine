"""
Configuration management for Project Cactus Spine.
Centralizes all environment variables and settings with validation.
"""
import os
from typing import Optional
from pydantic import BaseSettings, Field, validator
from dotenv import load_dotenv

load_dotenv()

class ProjectConfig(BaseSettings):
    """Validated configuration for the project."""
    
    # API Configuration
    DEEPSEEK_API_KEY: str = Field(..., env="DEEPSEEK_API_KEY")
    DEEPSEEK_API_BASE: str = "https://api.deepseek.com/v1"
    DEEPSEEK_MODEL: str = "deepseek-chat"
    
    # Firebase Configuration (CRITICAL: Ecosystem standard)
    FIREBASE_PROJECT_ID: str = Field(..., env="FIREBASE_PROJECT_ID")
    FIREBASE_CREDENTIALS_PATH: str = "firebase_credentials.json"
    
    # Performance Settings
    API_TIMEOUT: int = 30
    MAX_RETRIES: int = 3
    REQUEST_TIMEOUT: float = 60.0
    
    # Logging
    LOG_LEVEL: str = "INFO"
    ENABLE_STRUCTURED_LOGGING: bool = True
    
    # Safety & Fallbacks
    ENABLE_FALLBACK_MODEL: bool = True
    FALLBACK_MODEL: str = "gpt-3.5-turbo"
    MAX_TOKENS: int = 4096
    
    @validator("DEEPSEEK_API_KEY")
    def validate_api_key(cls, v):
        if not v or len(v) < 20:
            raise ValueError("Invalid API key format")
        return v
    
    @validator("LOG_LEVEL")
    def validate_log_level(cls, v):
        valid_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        if v.upper() not in valid_levels:
            raise ValueError(f"LOG_LEVEL must be one of {valid_levels}")
        return v.upper()
    
    class Config:
        env_file = ".env"
        case_sensitive = False

# Global configuration instance
config: ProjectConfig = ProjectConfig()

# Safe getter for environment variables
def get_env_var(key: str, default: Optional[str] = None) -> str:
    """Safely retrieve environment variable with validation."""
    value = os.getenv(key, default)
    if value is None:
        raise ValueError(f"Required environment variable {key} is not set")
    return value