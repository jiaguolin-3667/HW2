import cProfile
import io
import pstats
import time
import tracemalloc
from dataclasses import dataclass
from typing import Callable, List, Optional, Tuple

from models import MarketDataPoint
from models import Strategy


@dataclass
class ProfileResult:
    strategy: str
    n_ticks: int
    elapsed_sec: float
    peak_mem_mb: float
    cprofile_text: str


def run_strategy(strategy: Strategy, ticks: List[MarketDataPoint]) -> int:
    total_signals = 0
    for t in ticks:
        total_signals += len(strategy.generate_signals(t))
    return total_signals


def profile_strategy(
    strategy_factory: Callable[[], Strategy],
    ticks: List[MarketDataPoint],
    n_ticks: int,
    cprofile_lines: int = 20,
) -> ProfileResult:
    subset = ticks[:n_ticks]
    strategy_name = strategy_factory().__class__.__name__

    tracemalloc.start()
    t0 = time.perf_counter()
    run_strategy(strategy_factory(), subset)
    elapsed = time.perf_counter() - t0
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    pr = cProfile.Profile()
    pr.enable()
    run_strategy(strategy_factory(), subset)
    pr.disable()

    s = io.StringIO()
    stats = pstats.Stats(pr, stream=s).strip_dirs().sort_stats("cumtime")
    stats.print_stats(cprofile_lines)
    cprofile_text = s.getvalue()

    return ProfileResult(
        strategy=strategy_name,
        n_ticks=n_ticks,
        elapsed_sec=elapsed,
        peak_mem_mb=peak / (1024 * 1024),
        cprofile_text=cprofile_text,
    )


def profile_multiple_sizes(
    strategy_factory: Callable[[], Strategy],
    ticks: List[MarketDataPoint],
    sizes: List[int],
    cprofile_lines: int = 20,
) -> List[ProfileResult]:
    out: List[ProfileResult] = []
    for n in sizes:
        out.append(profile_strategy(strategy_factory, ticks, n, cprofile_lines=cprofile_lines))
    return out
