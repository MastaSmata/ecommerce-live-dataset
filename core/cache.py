from functools import lru_cache
import pandas as pd
import os


def resolve_path(file_name: str) -> str:
    """
    Resolves dataset file path safely across environments.
    """

    paths = [os.path.join("data", file_name), os.path.join("app", "data", file_name)]

    for path in paths:
        if os.path.exists(path):
            return path

    raise FileNotFoundError(f"Dataset not found: {file_name}")


@lru_cache(maxsize=16)
def load_csv_cached(file_name: str):
    """
    Loads CSV once into memory with caching.
    Intended for API layer only (NOT ETL logic).
    """

    path = resolve_path(file_name)

    df = pd.read_csv(path)

    # API-safe normalization only
    df = df.fillna("")

    return df
