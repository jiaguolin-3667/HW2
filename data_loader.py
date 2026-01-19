from __future__ import annotations

import csv
from datetime import datetime
from typing import List, Optional

from models import MarketDataPoint


def parse_timestamp(ts: str) -> datetime:
    ts = ts.strip()
    if ts.endswith("Z"):
        ts = ts[:-1] + "+00:00"
    return datetime.fromisoformat(ts)


def load_market_data(csv_path: str, limit: Optional[int] = None) -> List[MarketDataPoint]:
    data: List[MarketDataPoint] = []

    with open(csv_path, "r", newline="") as f:
        reader = csv.DictReader(f)

        required = {"timestamp", "symbol", "price"}
        if reader.fieldnames is None or not required.issubset(set(reader.fieldnames)):
            raise ValueError(f"CSV must contain columns {required}, got {reader.fieldnames}")

        for i, row in enumerate(reader):
            if limit is not None and i >= limit:
                break

            tick = MarketDataPoint(
                timestamp=parse_timestamp(row["timestamp"]),
                symbol=row["symbol"].strip(),
                price=float(row["price"]),
            )
            data.append(tick)

    return data
