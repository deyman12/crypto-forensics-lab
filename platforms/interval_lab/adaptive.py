"""Kangaroo jump-table comparison.

The teaching Kangaroo draws jump sizes uniformly from
[1, 2*mean]. Production implementations shape the jump
distribution (many small jumps, few large ones - powers of
two in Pons' Kangaroo), because the walk's mixing depends on
the distribution, not just the mean. This module runs the
same instances under both tables and reports step counts;
the honest result at lab scale is that the shaped table is
not reliably better - distribution folklore, like batch
inversion, has to earn its keep per implementation.
"""
import math
import sys

from labcore import ROOT
from labcore.crypto import point_add, point_mul

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import kangaroo_interval, make_lab_puzzle  # noqa: E402


def _shaped_table(width):
    mean_jump = max(1, math.isqrt(width) // 2)
    # powers of two up to ~4x the mean, repeated to fill 32 slots,
    # then rescaled so the table mean matches the uniform table's
    # mean - otherwise the comparison confounds shape with size
    sizes = []
    p = 1
    while p <= 4 * mean_jump:
        sizes.append(p)
        p *= 2
    raw = []
    i = 0
    while len(raw) < 32:
        raw.append(sizes[i % len(sizes)])
        i += 1
    raw_mean = sum(raw) / len(raw)
    scale = mean_jump / raw_mean
    table = [max(1, round(s * scale)) for s in raw]
    return table, [point_mul(j) for j in table]


def shaped_kangaroo(pub, lo, hi, seed=1):
    width = hi - lo
    jumps, jump_points = _shaped_table(width)

    def step(pt):
        idx = pt[0] % 32
        return point_add(pt, jump_points[idx]), jumps[idx]

    from interval_solver import point_sub  # noqa: F401  (parity with reference)
    dp_mask = (1 << max(1, (width.bit_length() // 4))) - 1
    tame_pos, tame_dist, table = point_mul(hi), 0, {}
    guard = 0
    while True:
        guard += 1
        if tame_pos[0] & dp_mask == 0:
            table[tame_pos] = tame_dist
        if guard > 40 * math.isqrt(width) + 1000:
            return None, guard
        tame_pos, d = step(tame_pos)
        tame_dist += d
        if tame_dist > 2 * width:
            break
    wild_pos, wild_dist, guard = pub, 0, 0
    while True:
        guard += 1
        if wild_pos in table:
            k = hi + table[wild_pos] - wild_dist
            if lo <= k < hi and point_mul(k) == pub:
                return k, guard
        if wild_dist > 4 * width or guard > 40 * math.isqrt(width) + 1000:
            return None, guard
        wild_pos, d = step(wild_pos)
        wild_dist += d


def compare_tables(bits: int = 20, instances: int = 3) -> list:
    rows = []
    for t in range(instances):
        secret, pub, lo, hi = make_lab_puzzle(bits, secret_fraction=0.2 + 0.2 * t)
        _, steps_u = kangaroo_interval(pub, lo, hi, seed=7 + t)
        _, steps_s = shaped_kangaroo(pub, lo, hi, seed=7 + t)
        rows.append({"instance": t, "uniform_steps": steps_u,
                     "shaped_steps": steps_s})
    return rows
