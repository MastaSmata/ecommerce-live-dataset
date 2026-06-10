import os
from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    # App Configuration
    app_title: str = os.getenv("API_TITLE", "E-commerce Mock API")
    app_version: str = os.getenv("API_VERSION", "1.0.0")
    environment: str = os.getenv("ENVIRONMENT", "development")
    log_level: str = os.getenv("LOG_LEVEL", "info")
    port: int = int(os.getenv("PORT", 8000))
    workers: int = int(os.getenv("WORKERS", 4))

    # Security
    cors_origins: list = os.getenv("CORS_ORIGINS", "http://localhost").split(",")
    allowed_hosts: list = os.getenv("ALLOWED_HOSTS", "*").split(",")
    docs_enabled: bool = os.getenv("API_DOCS_ENABLED", "false").lower() == "true"

    # Database (for future use)
    db_user: str = os.getenv("DB_USER", "admin")
    db_password: str = os.getenv("DB_PASSWORD", "changeme")
    db_name: str = os.getenv("DB_NAME", "dataset_cache")

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()


# Dataset configuration (immutable)
DATASETS = {
    "sales": "fact_sales.csv",
    "returns": "fact_returns.csv",
    "marketing": "fact_marketing.csv",
    "inventory": "fact_inventory.csv",
    "products": "dim_products.csv",
    "customers": "dim_customers.csv",
    "channels": "dim_channel.csv",
    "campaigns": "dim_campaign.csv",
}
