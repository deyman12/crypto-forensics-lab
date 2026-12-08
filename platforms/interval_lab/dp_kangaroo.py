"""Distinguished-points Kangaroo (both herds).

Experiment 04's teaching Kangaroo stores distinguished tame
points but checks every wild position against the table. The
production form (van Oorschot-Wiener, as in Pons' Kangaroo and
RCKangaroo) stores only distinguished points from *both* herds:
memory stays proportional to the number of DPs, herds can run
on different machines, and a collision is detected when a wild
DP lands on a tame DP. The cost is a small step overhead -
the wild herd walks, on average, half a DP-gap past the
collision point before reporting it.
"""
import math
import sys

from labcore import ROOT
from labcore.crypto import point_add, point_mul

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import make_lab_puzzle  # noqa: E402


def _jump_table(width: int, seed: int):
    mean_jump = max(1, math.isqrt(width) // 2)
    jumps, s = [], seed
    for _ in range(32):
        s = (1103515245 * s + 12345) % (2 ** 31)
        jumps.append((s % (2 * mean_jump)) + 1)
    return jumps, [point_mul(j) for j in jumps]


def dp_kangaroo(pub, lo, hi, dp_bits=4, seed=1):
    """Returns (key_or_None, steps, distinguished_points_stored)."""
    width = hi - lo
    jumps, jump_points = _jump_table(width, seed)
    mask = (1 << dp_bits) - 1

    def step(pt):
        idx = pt[0] % 32
        return point_add(pt, jump_points[idx]), jumps[idx]

    table = {}
    pos, dist, steps = point_mul(hi), 0, 0
    limit = 3 * width
    while dist < limit:
        if pos[0] & mask == 0:
            table[pos] = dist
        pos, d = step(pos)
        dist += d
        steps += 1
        if steps > 60 * math.isqrt(width) + 2000:
            return None, steps, len(table)

    pos, dist, wsteps = pub, 0, 0
    while dist < 2 * limit:
        if pos[0] & mask == 0 and pos in table:
            k = hi + table[pos] - dist
            if lo <= k < hi and point_mul(k) == pub:
                return k, steps + wsteps, len(table)
        pos, d = step(pos)
        dist += d
        wsteps += 1
        if wsteps > 60 * math.isqrt(width) + 2000:
            return None, steps + wsteps, len(table)
    return None, steps + wsteps, len(table)


def dp_demo(bits: int = 22, dp_bits: int = 4) -> dict:
    secret, pub, lo, hi = make_lab_puzzle(bits)
    found, steps, dps = dp_kangaroo(pub, lo, hi, dp_bits=dp_bits)
    return {"solved": found == secret, "steps": steps,
            "distinguished_points": dps, "bits": bits, "dp_bits": dp_bits}
