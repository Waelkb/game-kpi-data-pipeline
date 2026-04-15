from __future__ import annotations

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DB_PATH = DATA_DIR / "game_deals.db"
RAW_JSON_PATH = DATA_DIR / "raw_deals.json"
SAMPLE_JSON_PATH = DATA_DIR / "sample_deals.json"
TABLE_NAME = "game_deals"
