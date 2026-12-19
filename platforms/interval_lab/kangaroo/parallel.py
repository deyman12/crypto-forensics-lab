"""Simulated parallel Kangaroo over partitioned intervals.

Real puzzle pools split the search space across many machines.
This module models the arithmetic honestly: the interval is
partitioned into W subranges, each worker runs the lab Kangaroo
on its own subrange, and the run reports both

- wall-clock steps: the successful worker's step count (what
  the calendar feels), and
- total operations: roughly W x wall-clock (what the
  electricity bill feels),

because every worker burns steps until one of them collides.
Parallelism buys time with operations; it does not repeal the
square-root law.
"""
import sys

from labcore import ROOT

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import kangaroo_interval, make_lab_puzzle  # noqa: E402


def partition(lo: int, hi: int, workers: int) -> list:
    width = hi - lo
    step = width // workers
    parts = []
    for i in range(workers):
        a = lo + i * step
        b = hi if i == workers - 1 else lo + (i + 1) * step
        parts.append((a, b))
    return parts


def parallel_search(bits: int = 20, workers: int = 4) -> dict:
    secret, pub, lo, hi = make_lab_puzzle(bits)
    parts = partition(lo, hi, workers)
    wall = None
    winner = None
    for i, (a, b) in enumerate(parts):
        found, ops = kangaroo_interval(pub, a, b, seed=100 + i)
        if found == secret:
            wall, winner = ops, i
            break
    if wall is None:
        return {"solved": False, "workers": workers, "bits": bits}
    return {
        "solved": True,
        "workers": workers,
        "bits": bits,
        "winner": winner,
        "wall_steps": wall,
        "total_ops_estimate": wall * workers,
    }
