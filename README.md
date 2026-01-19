# HW2 – Runtime & Space Complexity in Financial Signal Processing

This project implements and analyzes multiple trading strategies with different runtime and space complexities. The goal is to understand how algorithmic design choices impact execution time and memory usage in financial signal processing systems.

## Project Structure

```
HW2/
├── models.py              # MarketDataPoint dataclass and Strategy interface
├── data_loader.py         # CSV ingestion and immutable data parsing
├── strategies.py          # Naive and windowed moving average strategies
├── profiler.py            # Runtime and memory profiling utilities
├── reporting.py           # Markdown report and plot generation
├── main.py                # Orchestrates data loading, strategy execution, profiling
├── generate_data.py       # Generates synthetic market data if CSV is not provided
├── tests/
│   └── test_strategies.py # Unit tests for strategy correctness
├── complexity_report.md   # Summary of results and analysis
├── runtime_vs_input.png   # Runtime scaling plot
└── memory_vs_input.png    # Memory usage scaling plot
```

## Setup

This project requires Python 3. The external dependencies are used for plotting and testing.

```bash
pip install matplotlib pytest
```

## Data

The project expects a CSV file named `market_data.csv` with the following columns:

- `timestamp`
- `symbol`
- `price`

If no dataset is provided, synthetic market data can be generated:

```bash
python generate_data.py
```

## Running the Analysis

Run the complete pipeline (data loading, strategy execution, profiling, and report generation):

```bash
python main.py
```

Outputs:

- `complexity_report.md`
- `runtime_vs_input.png`
- `memory_vs_input.png`

## Unit Tests

Run unit tests:

```bash
pytest
```

## Strategy Summary

- **NaiveMovingAverageStrategy**
  - Time Complexity: O(n) per tick
  - Space Complexity: O(n)
  - Recomputes the moving average using the full price history at each step.

- **WindowedMovingAverageStrategy**
  - Time Complexity: O(1) per tick
  - Space Complexity: O(k), where k is the window size
  - Maintains a fixed-size rolling window and updates the average incrementally.

Profiling results and scaling behavior are documented in `complexity_report.md`.
