# Runtime & Space Complexity Report

## Complexity Summary

- NaiveMovingAverageStrategy: Time O(n) per tick, Space O(n)

- WindowedMovingAverageStrategy: Time O(1) per tick, Space O(k)

## Benchmark Table

| Strategy | Ticks | Time (sec) | Peak Mem (MB) |
|---|---:|---:|---:|
| NaiveMovingAverageStrategy | 1000 | 0.001330 | 0.01 |
| NaiveMovingAverageStrategy | 10000 | 0.045590 | 0.08 |
| NaiveMovingAverageStrategy | 100000 | 3.748972 | 0.79 |
| WindowedMovingAverageStrategy | 1000 | 0.000946 | 0.00 |
| WindowedMovingAverageStrategy | 10000 | 0.009126 | 0.00 |
| WindowedMovingAverageStrategy | 100000 | 0.092719 | 0.00 |

## Profiling Hotspots (cProfile)

### NaiveMovingAverageStrategy @ 1000 ticks

```text
6004 function calls in 0.001 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    0.001    0.001 profiler.py:22(run_strategy)
     1000    0.000    0.000    0.001    0.000 strategies.py:11(generate_signals)
     1000    0.000    0.000    0.000    0.000 {built-in method builtins.sum}
     2000    0.000    0.000    0.000    0.000 {built-in method builtins.len}
     1000    0.000    0.000    0.000    0.000 {method 'setdefault' of 'dict' objects}
     1000    0.000    0.000    0.000    0.000 {method 'append' of 'list' objects}
        1    0.000    0.000    0.000    0.000 main.py:25(<lambda>)
        1    0.000    0.000    0.000    0.000 strategies.py:8(__init__)
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
```

### NaiveMovingAverageStrategy @ 10000 ticks

```text
60004 function calls in 0.042 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.002    0.002    0.042    0.042 profiler.py:22(run_strategy)
    10000    0.004    0.000    0.040    0.000 strategies.py:11(generate_signals)
    10000    0.036    0.000    0.036    0.000 {built-in method builtins.sum}
    20000    0.000    0.000    0.000    0.000 {built-in method builtins.len}
    10000    0.000    0.000    0.000    0.000 {method 'setdefault' of 'dict' objects}
    10000    0.000    0.000    0.000    0.000 {method 'append' of 'list' objects}
        1    0.000    0.000    0.000    0.000 main.py:25(<lambda>)
        1    0.000    0.000    0.000    0.000 strategies.py:8(__init__)
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
```

### NaiveMovingAverageStrategy @ 100000 ticks

```text
600004 function calls in 3.754 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.020    0.020    3.754    3.754 profiler.py:22(run_strategy)
   100000    0.050    0.000    3.731    0.000 strategies.py:11(generate_signals)
   100000    3.673    0.000    3.673    0.000 {built-in method builtins.sum}
   200000    0.005    0.000    0.005    0.000 {built-in method builtins.len}
   100000    0.004    0.000    0.004    0.000 {method 'setdefault' of 'dict' objects}
   100000    0.002    0.000    0.002    0.000 {method 'append' of 'list' objects}
        1    0.000    0.000    0.000    0.000 main.py:25(<lambda>)
        1    0.000    0.000    0.000    0.000 strategies.py:8(__init__)
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
```

### WindowedMovingAverageStrategy @ 1000 ticks

```text
7974 function calls in 0.001 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    0.001    0.001 profiler.py:22(run_strategy)
     1000    0.001    0.000    0.001    0.000 strategies.py:32(generate_signals)
     3000    0.000    0.000    0.000    0.000 {built-in method builtins.len}
     1000    0.000    0.000    0.000    0.000 {method 'setdefault' of 'dict' objects}
     1000    0.000    0.000    0.000    0.000 {method 'get' of 'dict' objects}
     1000    0.000    0.000    0.000    0.000 {method 'append' of 'collections.deque' objects}
      970    0.000    0.000    0.000    0.000 {method 'popleft' of 'collections.deque' objects}
        1    0.000    0.000    0.000    0.000 main.py:26(<lambda>)
        1    0.000    0.000    0.000    0.000 strategies.py:25(__init__)
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
```

### WindowedMovingAverageStrategy @ 10000 ticks

```text
79974 function calls in 0.009 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.001    0.001    0.009    0.009 profiler.py:22(run_strategy)
    10000    0.006    0.000    0.007    0.000 strategies.py:32(generate_signals)
    30000    0.001    0.000    0.001    0.000 {built-in method builtins.len}
    10000    0.000    0.000    0.000    0.000 {method 'setdefault' of 'dict' objects}
    10000    0.000    0.000    0.000    0.000 {method 'get' of 'dict' objects}
     9970    0.000    0.000    0.000    0.000 {method 'popleft' of 'collections.deque' objects}
    10000    0.000    0.000    0.000    0.000 {method 'append' of 'collections.deque' objects}
        1    0.000    0.000    0.000    0.000 main.py:26(<lambda>)
        1    0.000    0.000    0.000    0.000 strategies.py:25(__init__)
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
```

### WindowedMovingAverageStrategy @ 100000 ticks

```text
799974 function calls in 0.090 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.015    0.015    0.090    0.090 profiler.py:22(run_strategy)
   100000    0.059    0.000    0.073    0.000 strategies.py:32(generate_signals)
   300000    0.006    0.000    0.006    0.000 {built-in method builtins.len}
   100000    0.003    0.000    0.003    0.000 {method 'setdefault' of 'dict' objects}
   100000    0.003    0.000    0.003    0.000 {method 'get' of 'dict' objects}
   100000    0.002    0.000    0.002    0.000 {method 'append' of 'collections.deque' objects}
    99970    0.002    0.000    0.002    0.000 {method 'popleft' of 'collections.deque' objects}
        1    0.000    0.000    0.000    0.000 main.py:26(<lambda>)
        1    0.000    0.000    0.000    0.000 strategies.py:25(__init__)
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
```

## Plots

- runtime_vs_input.png

- memory_vs_input.png

## Discussion

The naive moving average strategy exhibits linear growth in runtime as the input size increases,
which is consistent with its O(n) per-tick time complexity due to recomputing the mean over the full
price history. In contrast, the windowed moving average strategy maintains a nearly constant runtime
and memory footprint, demonstrating O(1) time and O(k) space complexity. Profiling results confirm
that the primary bottleneck in the naive approach is the repeated summation operation, while the
optimized windowed approach avoids this overhead by maintaining a rolling sum. These results
highlight how algorithmic design choices directly impact scalability in financial signal processing systems.