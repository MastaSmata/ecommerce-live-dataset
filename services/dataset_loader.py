from core.query import get_table
from core.logger import get_logger

logger = get_logger("dataset_loader")


def get_dataset(table_name: str):
    """Retrieve dataset from PostgreSQL.

    Returns a list of records (dicts). Raises on empty/invalid.
    """

    records = get_table(table_name)

    if records is None or len(records) == 0:
        raise ValueError(f"Dataset is empty or invalid: {table_name}")

    logger.info(f"Loaded dataset from DB: {table_name} | rows={len(records)}")

    return records
