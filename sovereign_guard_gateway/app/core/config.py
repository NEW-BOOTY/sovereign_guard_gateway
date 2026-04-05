"""Copyright (c) 2025 Devin B. Royal. All Rights Reserved."""

"""File: app/core/config"""

from pydantic import BaseSettings

class Settings(BaseSettings):
    environment: str = "dev"
    audit_log_backend: str = "local"  # placeholder
    default_jurisdiction: str = "US"

    class Config:
        env_file = ".env"

settings = Settings()

