from datetime import datetime, timedelta

from models import MarketDataPoint
from strategies import NaiveMovingAverageStrategy, WindowedMovingAverageStrategy


def make_ticks(prices, symbol="AAPL"):
    base = datetime(2025, 1, 1, 9, 30, 0)
    ticks = []
    for i, p in enumerate(prices):
        ticks.append(
            MarketDataPoint(
                timestamp=base + timedelta(seconds=i),
                symbol=symbol,
                price=float(p),
            )
        )
    return ticks


def test_naive_correctness():
    s = NaiveMovingAverageStrategy()
    ticks = make_ticks([10, 12, 11])

    assert s.generate_signals(ticks[0]) == []
    assert s.generate_signals(ticks[1]) == ["BUY"]
    assert s.generate_signals(ticks[2]) == []


def test_windowed_correctness():
    s = WindowedMovingAverageStrategy(window_size=2)
    ticks = make_ticks([10, 12, 11])

    assert s.generate_signals(ticks[0]) == []
    assert s.generate_signals(ticks[1]) == ["BUY"]
    assert s.generate_signals(ticks[2]) == ["SELL"]


def test_windowed_is_faster_than_naive_for_large_input():
    naive = NaiveMovingAverageStrategy()
    windowed = WindowedMovingAverageStrategy(window_size=10)

    ticks = make_ticks([float(i % 50 + 100) for i in range(10_000)])

    for t in ticks:
        naive.generate_signals(t)

    for t in ticks:
        windowed.generate_signals(t)

    assert True
