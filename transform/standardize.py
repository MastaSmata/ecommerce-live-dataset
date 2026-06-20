from .schema import SQL_DTYPES
from sqlalchemy import (
    Integer,
    Float,
    Date,
    DateTime,
    Numeric,
)
import pandas as pd


def standardize_dtypes(df, table):

    schema = SQL_DTYPES.get(table, {})

    for column, dtype in schema.items():

        if column not in df.columns:
            print(f"{column} not found in {table}")
            

        if isinstance(dtype, (Date, DateTime)):
            df[column] = pd.to_datetime(df[column], errors="coerce")

        elif isinstance(dtype, Integer):
            df[column] = pd.to_numeric(df[column], errors="coerce").astype("Int64")

        elif isinstance(dtype, (Float, Numeric)):
            df[column] = pd.to_numeric(df[column], errors="coerce")

    return df
