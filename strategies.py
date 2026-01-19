from collections import deque
from typing import Deque, Dict, List

from models import MarketDataPoint, Strategy


# Time Complexity: O(n) per tick
# Space Complexity: O(n)
# Reason: recomputes the mean by iterating over the full price history at each tick
class NaiveMovingAverageStrategy(Strategy):
    def __init__(self) -> None:
        self.history: Dict[str, List[float]] = {}

    def generate_signals(self, tick: MarketDataPoint) -> List[str]:
        prices = self.history.setdefault(tick.symbol, [])
        prices.append(tick.price)

        avg = sum(prices) / len(prices)

        if tick.price > avg:
            return ["BUY"]
        if tick.price < avg:
            return ["SELL"]
        return []


# Time Complexity: O(1) per tick
# Space Complexity: O(k)
# Reason: maintains a fixed-size rolling window and updates the sum incrementally
class WindowedMovingAverageStrategy(Strategy):
    def __init__(self, window_size: int = 10) -> None:
        if window_size <= 0:
            raise ValueError("window_size must be > 0")
        self.k = window_size
        self.buffers: Dict[str, Deque[float]] = {}
        self.sums: Dict[str, float] = {}

    def generate_signals(self, tick: MarketDataPoint) -> List[str]:
        # O(1) operations except for sum in naive strategy
        buf = self.buffers.setdefault(tick.symbol, deque())
        s = self.sums.get(tick.symbol, 0.0)

        buf.append(tick.price)
        s += tick.price

        if len(buf) > self.k:
            s -= buf.popleft()

        self.sums[tick.symbol] = s
        avg = s / len(buf)

        if tick.price > avg:
            return ["BUY"]
        if tick.price < avg:
            return ["SELL"]
        return []


class OptimizedMovingAverageStrategy(WindowedMovingAverageStrategy):
    pass