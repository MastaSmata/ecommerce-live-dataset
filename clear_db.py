from sqlalchemy import text
from core.config import db_engine, DATASETS


def truncate_table(engine, table_name):
    with engine.begin() as conn:
        conn.execute(text(f"TRUNCATE TABLE {table_name}"))

for table in DATASETS.values():
    truncate_table(db_engine, table)
    print(f"{table} truncated successfully.")

