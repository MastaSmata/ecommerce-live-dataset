"""One-time CSV ingestion script.

Reads CSV files from the `data/` folder, does basic cleaning, and writes
them into PostgreSQL using SQLAlchemy's `to_sql` via pandas.

Run this manually during setup; it is NOT used by FastAPI at runtime.
"""

import os
from pathlib import Path
import pandas as pd
from sqlalchemy.exc import SQLAlchemyError
from db.connection import get_engine
from core.config import DATASETS
from dotenv import load_dotenv


def load_all(replace: bool = True):
    """Load all CSV files defined in DATASETS into PostgreSQL."""
    load_dotenv()

    data_dir = Path("data")
    engine = get_engine()

    for key, table in DATASETS.items():
        csv_name = f"{table}.csv" if not table.endswith(".csv") else table
        csv_path = data_dir / csv_name

        if not csv_path.exists():
            print(f"Skipping missing file: {csv_path}")
            continue

        print(f"Loading {csv_path} -> {table}")

        df = pd.read_csv(csv_path)

        # Basic cleaning
        df = df.fillna("")

        try:
            df.to_sql(
                table,
                engine,
                if_exists=("replace" if replace else "append"),
                index=False,
            )
            print(f"Loaded {len(df)} rows into {table}")
        except SQLAlchemyError as e:
            print(f"Failed to load {table}: {e}")


if __name__ == "__main__":
    load_all(replace=True)
