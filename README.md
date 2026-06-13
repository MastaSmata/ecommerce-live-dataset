# Dataset Hosting — CSV Ingestion & Runtime

This repository separates one-time CSV ingestion from runtime API access. CSV files are only used to populate the PostgreSQL database; FastAPI reads exclusively from the database at runtime.

## Architecture

CSV Files (data/) -> PostgreSQL (Aiven) -> FastAPI (runtime reads only from Postgres)

## One-time ingestion (setup)

1. Create a `.env` in the project root with these variables:

```
DB_HOST=your-aiven-host
DB_PORT=5432
DB_USER=youruser
DB_PASSWORD=yourpassword
DB_NAME=yourdbname
```

2. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

3. Run the ingestion script (reads CSVs from the `data/` folder and writes tables to Postgres):

```bash
python scripts/load_csv_to_postgres.py
```

- The script writes tables named according to `core/config.py` `DATASETS` mapping.
- It uses `if_exists="replace"` by default and performs basic null cleaning.

## Runtime (FastAPI)

- Start the API (it reads only from PostgreSQL; no CSV reads at runtime):

```bash
uvicorn main:app --host 0.0.0.0 --port 8080
```

- Endpoints: `GET /data/{dataset}` where `{dataset}` is one of the keys in `DATASETS` (for example, `customers`, `sales`). These endpoints query the Postgres tables.

## Notes

- CSV reads in runtime code are intentionally removed. Any attempt to use CSV reading functions in the API will raise an error.
- The ingestion script is idempotent for a full replace; modify it for incremental loads if needed.
- If you want schema control (types, constraints), create the tables in Postgres first and adapt the ingestion script to cast/validate columns.

Files of interest:
- `scripts/load_csv_to_postgres.py`
- `db/connection.py`
- `db/query.py`
- `main.py`
- `core/config.py`
