from pathlib import Path

from data_loader import load_market_data
from profiler import profile_multiple_sizes
from reporting import generate_all_reports
from strategies import NaiveMovingAverageStrategy, WindowedMovingAverageStrategy


def main() -> None:
    csv_path = Path("market_data.csv")

    if not csv_path.exists():
        from generate_data import generate_market_data
        generate_market_data(
            output_path=str(csv_path),
            n_ticks=100_000,
            symbols=["AAPL", "MSFT", "GOOG"],
        )

    ticks = load_market_data(str(csv_path))

    sizes = [1_000, 10_000, 100_000]

    results = []
    results += profile_multiple_sizes(lambda: NaiveMovingAverageStrategy(), ticks, sizes)
    results += profile_multiple_sizes(lambda: WindowedMovingAverageStrategy(window_size=10), ticks, sizes)

    generate_all_reports(results)
    print("Generated: complexity_report.md, runtime_vs_input.png, memory_vs_input.png")


if __name__ == "__main__":
    main()
