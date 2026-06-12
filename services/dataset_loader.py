from core.cache import load_csv_cached
from core.logger import get_logger

logger = get_logger("dataset_loader")


def get_dataset(file_name: str):
    """
    Retrieves dataset from cache layer.
    Raises error if dataset cannot be loaded.
    """

    df = load_csv_cached(file_name)

    if df is None or df.empty:
        raise ValueError(f"Dataset is empty or invalid: {file_name}")

    logger.info(f"Loaded dataset: {file_name} | rows={len(df)}")

    return df
