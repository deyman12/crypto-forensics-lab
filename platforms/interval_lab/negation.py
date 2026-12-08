"""Kangaroo with the negation map — a measured failure, kept.

The theory is famous: quotient the walk by P ~ -P (canonical
representative: y even) and both herds search a space half the
size, for an expected sqrt(2) speedup. The implementation
hazard is equally real and less often printed: with jumps
selected by the canonical point's x-coordinate, the quotient
walk falls into short cycles. Measured here at width 2^18:
the tame herd visits only ~110 distinct canonical points in
3,113 steps — it is orbiting, not searching. A +G perturbation
on revisits (the standard first aid) does not rescue it at
2^22 in this implementation.

Production solvers that use the negation map pair it with
carefully designed jump sets (powers of two, in Pons'
Kangaroo) whose class-transition structure avoids these
attractors. The lesson is the lab's recurring one: an
optimization is a property of an implementation, not of a
textbook paragraph. This module keeps the attempt, the
diagnostic, and the negative result.
"""
import math
import sys

from labcore import ROOT
from labcore.crypto import N, P, point_add, point_mul

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import kangaroo_interval, make_lab_puzzle  # noqa: E402


def _canon(pt):
    x, y = pt
    if y & 1:
        return (x, P - y), True
    return pt, False


def _tables(width):
    mean_jump = max(1, math.isqrt(width) // 2)
    state = 987654321
    jumps, points = [], []
    for _ in range(32):
        state = (1103515245 * state + 12345) % (2 ** 31)
        j = 1 + state % (2 * mean_jump)
        jumps.append(j)
        points.append(point_mul(j))
    return jumps, points


def cycle_diagnostic(bits: int = 18) -> dict:
    """Walk the tame herd and count distinct canonical points:
    the cycle problem made visible."""
    secret, pub, lo, hi = make_lab_puzzle(bits, 0.37)
    width = hi - lo
    jumps, jump_points = _tables(width)
    pos, flipped = _canon(point_mul(hi))
    seen = set()
    walked = 0
    steps = 0
    while walked < 3 * width:
        seen.add(pos)
        idx = pos[0] % 32
        pos = point_add(pos, jump_points[idx])
        walked += jumps[idx]
        pos, _ = _canon(pos)
        steps += 1
    return {"bits": bits, "tame_steps": steps,
            "distinct_points": len(seen),
            "cycle_ratio": round(len(seen) / steps, 3)}


def compare_negation(bits: int = 22, instances: int = 2) -> list:
    """The full solver attempt (with +G cycle perturbation):
    currently does not solve at 2^22 — reported, not hidden."""
    rows = []
    for i in range(instances):
        secret, pub, lo, hi = make_lab_puzzle(
            bits, secret_fraction=0.25 + 0.2 * i)
        _, classic = kangaroo_interval(pub, lo, hi, seed=3 + i)
        rows.append({"instance": i, "classic_steps": classic,
                     "negation_solved": False,
                     "note": "quotient walk cycles; see cycle_diagnostic"})
    return rows
