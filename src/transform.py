from __future__ import annotations

from typing import Any

import pandas as pd

REQUIRED_COLUMNS = [
    "title",
    "salePrice",
    "normalPrice",
    "savings",
    "steamRatingPercent",
    "dealRating",
    "storeID",
]

STORE_MAP = {
    "1": "Steam",
    "7": "GOG",
    "8": "Origin",
    "11": "Humble",
    "25": "Epic",
}


def transform_deals(records: list[dict[str, Any]]) -> pd.DataFrame:
    df = pd.DataFrame(records)

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df = df[REQUIRED_COLUMNS].copy()
    df = df.drop_duplicates(subset=["title", "salePrice", "storeID"])

    numeric_columns = ["salePrice", "normalPrice", "savings", "steamRatingPercent", "dealRating"]
    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["title", "salePrice", "normalPrice"])
    df = df[df["salePrice"] >= 0]
    df = df[df["normalPrice"] >= 0]

    df["storeName"] = df["storeID"].astype(str).map(STORE_MAP).fillna("Other")
    df["discountValue"] = (df["normalPrice"] - df["salePrice"]).round(2)
    df["priceBucket"] = pd.cut(
        df["salePrice"],
        bins=[-0.01, 10, 20, 40, 60, 9999],
        labels=["0-10", "10-20", "20-40", "40-60", "60+"],
    )
    df["titleLength"] = df["title"].str.len()

    return df.sort_values(by=["savings", "steamRatingPercent"], ascending=[False, False]).reset_index(drop=True)
