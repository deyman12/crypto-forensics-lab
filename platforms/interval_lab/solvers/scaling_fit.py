"""Empirical scaling fit: does the square-root law show up in
the lab's own benchmark data?

Round 11-14 reported solver times per width. This module fits
log2(time) against interval width in bits across repeated
benchmarks; the slope is the empirical cost exponent per bit.
Theory says ~0.5 for BSGS and Kangaroo (cost ~ 2^(bits/2)) and
1.0 for brute force. A fitted slope materially above 0.5 would
mean the implementations leak performance somewhere - the same
implementation-artifact question the fast-LLL round raised.
"""
import math

from platforms.interval_lab.solvers.benchmark import bench_widths

BITS = (16, 20, 24, 28)


def _slope(xs, ys):
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den if den else 0.0


def scaling_fit(bits=BITS, reps=2) -> dict:
    rows = bench_widths(bits, repeats=reps)
    out = {}
    for solver in ("bsgs", "kangaroo"):
        xs = [r["bits"] for r in rows]
        ys = [math.log2(max(r[solver]["mean_s"], 1e-9)) for r in rows]
        out[solver] = round(_slope(xs, ys), 3)
    out["theory"] = 0.5
    return out
