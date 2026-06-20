from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()


def require(name):
    value = os.getenv(name)
    if value is None or value == "":
        raise EnvironmentError(f"Missing env var: {name}")
    return value


def require_port(name, default=None):
    value = os.getenv(name, default)
    if value is None or value == "":
        raise EnvironmentError(f"Missing port env var: {name}")
    return value


# ---------------- POSTGRES ----------------
POSTGRES_USER = require("POSTGRES_USER")
POSTGRES_PASSWORD = require("POSTGRES_PASSWORD")
POSTGRES_HOST = require("POSTGRES_HOST")
POSTGRES_PORT = require_port("POSTGRES_PORT", "5432")
POSTGRES_DB = require("POSTGRES_NAME")

db_engine = create_engine(
    f"postgresql+psycopg2://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
    f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
)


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
