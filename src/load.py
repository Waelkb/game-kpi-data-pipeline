from __future__ import annotations

import sqlite3

import pandas as pd

from utils import DB_PATH, TABLE_NAME


def load_to_sqlite(df: pd.DataFrame) -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql(TABLE_NAME, conn, if_exists="replace", index=False)
