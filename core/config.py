import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = ROOT_DIR / ".env"
load_dotenv(dotenv_path=ENV_FILE)


def _required_env(name: str) -> str:
    value = os.getenv(name)
    if value is None or value == "":
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


# Database settings (required via environment or .env)
DB_HOST: str = _required_env("DB_HOST")
DB_PORT: int = int(_required_env("DB_PORT"))
DB_NAME: str = _required_env("DB_NAME")
DB_USER: str = _required_env("DB_USER")
DB_PASSWORD: str = _required_env("DB_PASSWORD")


# Dataset configuration (immutable)
DATASETS = {
    # keys used by API -> corresponding table names in PostgreSQL
    "sales": "fact_sales",
    "returns": "fact_returns",
    "marketing": "fact_marketing",
    "inventory": "fact_inventory",
    "products": "dim_products",
    "customers": "dim_customers",
    "channels": "dim_channel",
    "campaigns": "dim_campaign",
}

