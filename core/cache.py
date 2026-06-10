from functools import lru_cache
import pandas as pd
import os

# Prefer top-level app/data (when deployed), but fall back to original location
PRIMARY_DATA_PATH = os.path.join("app", "data")


@lru_cache(maxsize=32)
def load_csv_cached(file_name: str):
    # Try primary path first
    primary = os.path.join(PRIMARY_DATA_PATH, file_name)

    if os.path.exists(primary):
        path = primary
    
    else:
        # Let pandas raise a clear FileNotFoundError
        path = primary

    df = pd.read_csv(path)

    # API-safe cleanup only (NOT analytics logic)
    df = df.fillna("")

    return df
