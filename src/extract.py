from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import requests

from utils import RAW_JSON_PATH, SAMPLE_JSON_PATH

API_URL = "https://www.cheapshark.com/api/1.0/deals"
DEFAULT_PARAMS = {
    "storeID": "1",
    "upperPrice": "60",
    "pageSize": "40",
}


def fetch_deals(use_sample: bool = False) -> list[dict[str, Any]]:
    if use_sample:
        return load_sample_data()

    response = requests.get(API_URL, params=DEFAULT_PARAMS, timeout=20)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, list):
        raise ValueError("Unexpected API response format.")
    return data


def save_raw_data(data: list[dict[str, Any]], output_path: Path = RAW_JSON_PATH) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_sample_data(sample_path: Path = SAMPLE_JSON_PATH) -> list[dict[str, Any]]:
    with sample_path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("Sample file must contain a list of records.")
    return data
