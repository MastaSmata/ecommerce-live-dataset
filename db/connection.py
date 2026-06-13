from functools import lru_cache
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from core.config import DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD


@lru_cache()
def get_engine() -> Engine:
    """Create and cache a SQLAlchemy engine using direct environment values."""
    url = (
        f"postgresql+psycopg2://{DB_USER}"
        f":{DB_PASSWORD}@{DB_HOST}"
        f":{DB_PORT}/{DB_NAME}"
    )

    # Basic pool settings for production-like behavior
    engine = create_engine(
        url,
        pool_size=5,
        max_overflow=10,
        pool_pre_ping=True,
        pool_timeout=30,
    )

    return engine
