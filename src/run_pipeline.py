from __future__ import annotations

import argparse

from extract import fetch_deals, save_raw_data
from load import load_to_sqlite
from transform import transform_deals


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the game deals ETL pipeline.")
    parser.add_argument("--use-sample", action="store_true", help="Use local sample data instead of calling the API.")
    args = parser.parse_args()

    records = fetch_deals(use_sample=args.use_sample)
    save_raw_data(records)
    df = transform_deals(records)
    load_to_sqlite(df)

    print(f"Pipeline completed successfully. {len(df)} records loaded.")


if __name__ == "__main__":
    main()
