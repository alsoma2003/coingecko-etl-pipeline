# src/extract.py
from __future__ import annotations

import requests
import json
from datetime import datetime, timezone
from pathlib import Path


def fetch_markets(ids: list[str], vs_currency: str = "usd") -> list[dict]:
    """
    Fetch market data for a list of coins from CoinGecko.
    Returns a list of dictionaries (JSON objects).
    """
    url = "https://api.coingecko.com/api/v3/coins/markets"

    params = {
        "vs_currency": vs_currency,
        "ids": ",".join(ids),          # convierte ["bitcoin","ethereum"] -> "bitcoin,ethereum"
        "order": "market_cap_desc",
        "per_page": 250,
        "page": 1,
    }



    response = requests.get(url, params=params, timeout=30)

    # Si la API responde con error, mostramos info útil
    if response.status_code != 200:
        raise RuntimeError(
            f"CoinGecko error {response.status_code}: {response.text}"
        )

    return response.json()
def save_raw_json(data: list[dict], prefix: str = "coingecko_markets") -> str:
    """
    Save raw JSON data to data/raw with a timestamped filename.
    Returns the filepath as a string.
    """
    raw_dir = Path("data/raw")
    raw_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%SZ")
    filepath = raw_dir / f"{prefix}_{timestamp}.json"

    with filepath.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    return str(filepath)

if __name__ == "__main__":
    coins = ["bitcoin", "ethereum", "solana"]
    data = fetch_markets(coins, vs_currency="usd")
    path = save_raw_json(data)
    print("Saved raw file to:", path)
    print("Records:", len(data))
    if len(data) > 0:
        print("Example keys:", list(data[0].keys()))
        print("First coin:", data[0].get("id"), "price:", data[0].get("current_price"))


