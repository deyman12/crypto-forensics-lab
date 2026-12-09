"""Negation map, second construction: walk full, store
canonical.

Round 20's quotient walk cycles because the jump function
sees only canonical points. This construction keeps the
classic full-point walks (no quotient dynamics, no cycles)
and uses the negation map only in *storage*: the tame herd
stores canonical representatives of its distinguished
points, which silently also stores the mirror trail - every
stored point represents both P and -P. The wild herd checks
its own distinguished points canonically and, on a hit,
tries both exponent signs. The effective target trail is
twice as long for the same memory.

Measured at 2^22 (wild-herd steps, the metric Experiment 04
reports): the mirror solver solves every instance - unlike
the quotient walk - but its step counts are in the same
ballpark as the classic solver (2,930 vs 2,361; 2,383 vs
1,759; 1,827 vs 3,501; 1,253 vs 525). The textbook sqrt(2)
advantage does not materialize measurably at lab scale,
where DP density and walk variance dominate. What the
construction does prove is narrower and still useful: the
negation map's benefit, when it exists, lives in the storage
quotient - and its famous failure lives in the walk quotient.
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
    state = 1234567
    jumps, points = [], []
    for _ in range(32):
        state = (1103515245 * state + 12345) % (2 ** 31)
        j = 1 + state % (2 * mean_jump)
        jumps.append(j)
        points.append(point_mul(j))
    return jumps, points


def mirror_kangaroo(pub, lo, hi):
    width = hi - lo
    jumps, jump_points = _tables(width)
    dp_mask = (1 << max(1, width.bit_length() // 4)) - 1
    max_walk = 2 * width

    # tame herd: full walk from hi; store canonical DPs with
    # the canonical exponent (negated when flipped)
    pos, dist = point_mul(hi), 0
    table = {}
    steps = 0
    while dist < max_walk:
        if pos[0] & dp_mask == 0:
            can, flipped = _canon(pos)
            table[can] = -(hi + dist) if flipped else hi + dist
        idx = pos[0] % 32
        pos = point_add(pos, jump_points[idx])
        dist += jumps[idx]
        steps += 1

    # wild herd: full walk from pub; canonical DP lookup.
    # Returns wild steps (the metric Experiment 04's solver
    # reports) so the comparison is like for like.
    pos, t = pub, 0
    steps_w = 0
    while t < 6 * width:
        if pos[0] & dp_mask == 0:
            can, _ = _canon(pos)
            if can in table:
                v = table[can]
                for cand in ((v - t) % N, (-v - t) % N):
                    if lo <= cand < hi and point_mul(cand) == pub:
                        return cand, steps_w
        idx = pos[0] % 32
        pos = point_add(pos, jump_points[idx])
        t += jumps[idx]
        steps_w += 1
    return None, steps_w


def compare_mirror(bits: int = 22, instances: int = 3) -> list:
    rows = []
    for i in range(instances):
        secret, pub, lo, hi = make_lab_puzzle(
            bits, secret_fraction=0.25 + 0.2 * i)
        _, classic = kangaroo_interval(pub, lo, hi, seed=3 + i)
        found, mirror = mirror_kangaroo(pub, lo, hi)
        rows.append({"instance": i, "classic_steps": classic,
                     "mirror_steps": mirror, "solved": found == secret})
    return rows
