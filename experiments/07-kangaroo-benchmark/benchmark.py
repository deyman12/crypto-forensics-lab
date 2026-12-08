#!/usr/bin/env python3
"""Experiment 07 - Benchmark: BSGS vs Pollard Kangaroo vs brute force.

Experiment 04 introduced both interval solvers. This benchmark
measures them on the lab's own puzzles at increasing interval
widths and compares against the brute-force average, producing
the scaling table the report quotes:

- brute force grows linearly with the interval width,
- BSGS and Kangaroo grow with its square root,
- BSGS pays for that with square-root MEMORY (a dict of points),
  Kangaroo with probabilistic runtime at near-constant memory.

Pure Python, so absolute times are unrepresentative of GPU tools;
the *ratios* between rows are the result. All keys are the lab's.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
                       "experiments" / "04-interval-ecdlp"))
from interval_solver import bsgs_interval, kangaroo_interval, make_lab_puzzle  # noqa: E402


def bench(bits):
    secret, pub, lo, hi = make_lab_puzzle(bits)
    width = hi - lo
    row = {"bits": bits, "width": width}
    t0 = time.time()
    found, ops = bsgs_interval(pub, lo, hi)
    row["bsgs_s"] = time.time() - t0
    row["bsgs_ok"] = found == secret
    row["bsgs_ops"] = ops
    t0 = time.time()
    found, ops = kangaroo_interval(pub, lo, hi)
    row["kang_s"] = time.time() - t0
    row["kang_ok"] = found == secret
    row["kang_ops"] = ops
    return row


def main():
    print(f"{'bits':>4} {'width':>12} {'brute avg':>12} "
          f"{'BSGS ops':>10} {'BSGS s':>8} {'Kang ops':>10} {'Kang s':>8} ok")
    for bits in (20, 24, 28):
        r = bench(bits)
        print(f"{r['bits']:>4} {r['width']:>12,} {r['width'] // 2:>12,} "
              f"{r['bsgs_ops']:>10,} {r['bsgs_s']:>8.2f} "
              f"{r['kang_ops']:>10,} {r['kang_s']:>8.2f} "
              f"{r['bsgs_ok'] and r['kang_ok']}")
    print("\nReading the table:")
    print("- Each +4 bits multiplies the width (and brute-force cost) by 16.")
    print("- Solver operations multiply by ~4 = sqrt(16): the square-root law.")
    print("- Extrapolate: a 70-bit interval needs ~2^35 solver operations")
    print("  (GPU-months for a pool, as the real Puzzle shows for its")
    print("  public-key numbers) - and brute force without a public key")
    print("  needs the full 2^70, which is why #71 is still unsolved.")


if __name__ == "__main__":
    main()
