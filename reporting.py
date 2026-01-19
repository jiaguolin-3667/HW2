from pathlib import Path
from typing import List

import matplotlib.pyplot as plt

from profiler import ProfileResult


def write_report_md(
    results: List[ProfileResult],
    out_path: str = "complexity_report.md",
    runtime_png: str = "runtime_vs_input.png",
    memory_png: str = "memory_vs_input.png",
) -> None:
    p = Path(out_path)

    lines = []
    lines.append("# Runtime & Space Complexity Report\n")

    lines.append("## Complexity Summary\n")
    lines.append("- NaiveMovingAverageStrategy: Time O(n) per tick, Space O(n)\n")
    lines.append("- WindowedMovingAverageStrategy: Time O(1) per tick, Space O(k)\n")

    lines.append("## Benchmark Table\n")
    lines.append("| Strategy | Ticks | Time (sec) | Peak Mem (MB) |")
    lines.append("|---|---:|---:|---:|")
    for r in results:
        lines.append(f"| {r.strategy} | {r.n_ticks} | {r.elapsed_sec:.6f} | {r.peak_mem_mb:.2f} |")

    lines.append("\n## Profiling Hotspots (cProfile)\n")
    for r in results:
        lines.append(f"### {r.strategy} @ {r.n_ticks} ticks\n")
        lines.append("```text")
        lines.append(r.cprofile_text.strip())
        lines.append("```\n")

    lines.append("## Plots\n")
    lines.append(f"- {runtime_png}\n")
    lines.append(f"- {memory_png}\n")

    p.write_text("\n".join(lines), encoding="utf-8")


def plot_runtime(results: List[ProfileResult], out_path: str = "runtime_vs_input.png") -> None:
    strategies = sorted({r.strategy for r in results})
    for s in strategies:
        xs = [r.n_ticks for r in results if r.strategy == s]
        ys = [r.elapsed_sec for r in results if r.strategy == s]
        plt.plot(xs, ys, marker="o", label=s)
    plt.xlabel("Input size (ticks)")
    plt.ylabel("Runtime (seconds)")
    plt.title("Runtime vs Input Size")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def plot_memory(results: List[ProfileResult], out_path: str = "memory_vs_input.png") -> None:
    strategies = sorted({r.strategy for r in results})
    for s in strategies:
        xs = [r.n_ticks for r in results if r.strategy == s]
        ys = [r.peak_mem_mb for r in results if r.strategy == s]
        plt.plot(xs, ys, marker="o", label=s)
    plt.xlabel("Input size (ticks)")
    plt.ylabel("Peak memory (MB)")
    plt.title("Peak Memory vs Input Size")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def generate_all_reports(
    results: List[ProfileResult],
    md_path: str = "complexity_report.md",
    runtime_png: str = "runtime_vs_input.png",
    memory_png: str = "memory_vs_input.png",
) -> None:
    plot_runtime(results, runtime_png)
    plot_memory(results, memory_png)
    write_report_md(results, md_path, runtime_png, memory_png)
