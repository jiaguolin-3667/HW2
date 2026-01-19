from __future__ import annotations

import csv
import random
from datetime import datetime, timedelta
from typing import List


def generate_market_data(
    output_path: str,
    n_ticks: int,
    symbols: List[str] = None,
    start_price: float = 100.0,
) -> None:
    if symbols is None:
        symbols = ["AAPL"]

    start_time = datetime(2025, 1, 1, 9, 30, 0)
    current_time = start_time
    prices = {s: start_price for s in symbols}

    with open(output_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "symbol", "price"])

        for i in range(n_ticks):
            symbol = random.choice(symbols)

            prices[symbol] += random.uniform(-0.5, 0.5)
            prices[symbol] = max(1.0, prices[symbol])

            writer.writerow([
                current_time.isoformat(),
                symbol,
                round(prices[symbol], 2),
            ])

            current_time += timedelta(seconds=1)


if __name__ == "__main__":
    generate_market_data(
        output_path="market_data.csv",
        n_ticks=100_000,
        symbols=["AAPL", "MSFT", "GOOG"],
    )
    print("Generated market_data.csv")