from core.cache import load_csv_cached
from core.logger import get_logger

logger = get_logger("dataset_loader")


def get_dataset(file_name: str):
    try:
        df = load_csv_cached(file_name)
        logger.info(f"Loaded dataset: {file_name} | rows={len(df)}")
        return df

    except Exception as e:
        logger.error(f"Failed loading {file_name}: {str(e)}")
        return None
