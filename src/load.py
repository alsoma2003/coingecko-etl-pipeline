from __future__ import annotations

import os
from dotenv import load_dotenv 

import psycopg
import pandas as pd
load_dotenv()

def get_conn() -> psycopg.Connection:
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )


def ensure_schema(conn: psycopg.Connection) -> None:
    sql = """
    CREATE TABLE IF NOT EXISTS fact_coin_markets (
        coin_id TEXT NOT NULL,
        last_updated TIMESTAMPTZ NOT NULL,
        symbol TEXT,
        name TEXT,
        current_price NUMERIC,
        market_cap NUMERIC,
        total_volume NUMERIC,
        extracted_at TIMESTAMPTZ,
        PRIMARY KEY (coin_id, last_updated)
    );
    """
    with conn.cursor() as cur:
        cur.execute(sql)
    conn.commit()


def upsert_fact_coin_markets(conn: psycopg.Connection, df: pd.DataFrame) -> int:
    df = df.copy()
    df["extracted_at"] = pd.to_datetime(df["extracted_at"], utc=True)

    sql = """
    INSERT INTO fact_coin_markets (
        coin_id, last_updated, symbol, name,
        current_price, market_cap, total_volume, extracted_at
    )
    VALUES (
        %(coin_id)s, %(last_updated)s, %(symbol)s, %(name)s,
        %(current_price)s, %(market_cap)s, %(total_volume)s, %(extracted_at)s
    )
    ON CONFLICT (coin_id, last_updated)
    DO UPDATE SET
        symbol = EXCLUDED.symbol,
        name = EXCLUDED.name,
        current_price = EXCLUDED.current_price,
        market_cap = EXCLUDED.market_cap,
        total_volume = EXCLUDED.total_volume,
        extracted_at = EXCLUDED.extracted_at;
    """

    records = df.to_dict(orient="records")

    with conn.cursor() as cur:
        cur.executemany(sql, records)

    conn.commit()
    return len(records)
