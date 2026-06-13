from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from db.connection import get_engine
from typing import List, Dict, Any
from core.logger import get_logger

logger = get_logger("db")


def get_table(table_name: str) -> List[Dict[str, Any]]:
    """Return all rows from the given table as a list of dicts.

    This function executes a simple SELECT * and returns JSON-ready
    records for FastAPI endpoints.
    """
    engine = get_engine()

    try:
        with engine.connect() as conn:
            result = conn.execute(text(f"SELECT * FROM {table_name};"))
            rows = [dict(row._mapping) for row in result]

        return rows

    except SQLAlchemyError as e:
        logger.error(f"DB query failed for table {table_name}: {e}")
        raise
