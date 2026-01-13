# src/main.py
from __future__ import annotations
from src.load import get_conn, ensure_schema, upsert_fact_coin_markets

from src.extract import fetch_markets, save_raw_json
from src.transform import transform_markets


def run_pipeline() -> None:
    coins = ["bitcoin", "ethereum", "solana"]

    # 1) Extract
    raw_data = fetch_markets(coins, vs_currency="usd")
    print("Extracted records:", len(raw_data))

    # 2) Save raw
    raw_path = save_raw_json(raw_data)
    print("Saved raw file to:", raw_path)

    # 3) Transform
    df = transform_markets(raw_data)
    print("\nTransformed dataframe preview:")
    print(df.head())

    print("\nDtypes:")
    print(df.dtypes)

        # 4) Load
    conn = get_conn()
    ensure_schema(conn)
    rows = upsert_fact_coin_markets(conn, df)
    conn.close()

    print(f"\nUpserted rows into Postgres: {rows}")



if __name__ == "__main__":
    run_pipeline()
