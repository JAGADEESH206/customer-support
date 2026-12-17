"""Application configuration settings."""

import os
from functools import lru_cache
from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # App settings
    app_env: str = Field(default="development", env="APP_ENV")
    secret_key: str = Field(..., env="SECRET_KEY")
    algorithm: str = Field(default="HS256", env="ALGORITHM")
    access_token_expire_minutes: int = Field(default=30, env="ACCESS_TOKEN_EXPIRE_MINUTES")

    # Database
    database_url: str = Field(..., env="DATABASE_URL")
    redis_url: str = Field(default="redis://localhost:6379/0", env="REDIS_URL")

    # External APIs
    groq_api_key: str = Field(..., env="GROQ_API_KEY")
    groq_base_url: str = Field(default="https://api.groq.com/v1", env="GROQ_BASE_URL")

    # Hindsight
    hindsight_api_key: str = Field(..., env="HINDSIGHT_API_KEY")
    hindsight_api_url: str = Field(default="https://api.hindsight.vectorize.io", env="HINDSIGHT_API_URL")
    hindsight_project_id: str = Field(..., env="HINDSIGHT_PROJECT_ID")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


# Create module-level settings
settings = get_settings()