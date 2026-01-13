# src/transform.py
from __future__ import annotations

from datetime import datetime, timezone
import pandas as pd


def transform_markets(raw_data: list[dict]) -> pd.DataFrame:
    """
    Transform CoinGecko /coins/markets raw JSON into a clean dataframe.
    """
    df = pd.DataFrame(raw_data)

    # Quedan solo las columnas que nos interesan
    keep_cols = [
        "id",
        "symbol",
        "name",
        "current_price",
        "market_cap",
        "total_volume",
        "last_updated",
    ]
    df = df[keep_cols].copy()

    # Renombramos columnas para que encajen con el esquema de la tabla
    df = df.rename(
        columns={
            "id": "coin_id",
        }
    )

    # Añadimos metadata del pipeline
    df["extracted_at"] = datetime.now(timezone.utc).isoformat()

    # Aseguramos tipos numéricos 
    num_cols = ["current_price", "market_cap", "total_volume"]
    for c in num_cols:
        df[c] = pd.to_numeric(df[c], errors="coerce")

    # last_updated viene como string ISO, lo convertimos a datetime
    df["last_updated"] = pd.to_datetime(df["last_updated"], errors="coerce", utc=True)

    return df

