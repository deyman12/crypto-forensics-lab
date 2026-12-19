"""Mirror storage for the distinguished-points Kangaroo.

Round 21's mirror construction (negation2.py) checked
canonical forms at every wild step against a full tame
table. This variant brings the mirror into the DP design:
both herds store only distinguished points, the tame herd
stores them canonically (each entry silently also covers
the mirror point), and the wild herd looks up canonically
and tries both exponent signs on a hit. Compared against
dp_kangaroo on identical instances with both step metrics
reported (wild-only and total), because the two solvers'
native counters differ. Measured at 2^22: total steps are
comparable, but the mirror's *wild* phase, the part that
must wait for the tame table, is several times shorter,
and it stores slightly fewer points (530 vs 587) for the
same DP density, since canonical entries cover two points
each.
"""
import sys

from labcore import ROOT
from labcore.crypto import N, point_add, point_mul

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import make_lab_puzzle  # noqa: E402

from platforms.interval_lab.kangaroo.dp_kangaroo import dp_kangaroo
from platforms.interval_lab.kangaroo.negation2 import _canon, _tables


def mirror_dp_kangaroo(pub, lo, hi, dp_bits=4, seed=1):
    width = hi - lo
    jumps, jump_points = _tables(width)
    dp_mask = (1 << dp_bits) - 1

    pos, dist = point_mul(hi), 0
    table = {}
    steps = 0
    while dist < 3 * width:
        if pos[0] & dp_mask == 0:
            can, flipped = _canon(pos)
            table[can] = -(hi + dist) if flipped else hi + dist
        idx = pos[0] % 32
        pos = point_add(pos, jump_points[idx])
        dist += jumps[idx]
        steps += 1

    pos, t = pub, 0
    steps_w = 0
    while t < 6 * width:
        if pos[0] & dp_mask == 0:
            can, _ = _canon(pos)
            if can in table:
                v = table[can]
                for cand in ((v - t) % N, (-v - t) % N):
                    if lo <= cand < hi and point_mul(cand) == pub:
                        return cand, steps_w, steps + steps_w, len(table)
        idx = pos[0] % 32
        pos = point_add(pos, jump_points[idx])
        t += jumps[idx]
        steps_w += 1
    return None, steps_w, steps + steps_w, len(table)


def compare_mirror_dp(bits: int = 22, dp_bits: int = 4,
                      instances: int = 3) -> list:
    rows = []
    for i in range(instances):
        secret, pub, lo, hi = make_lab_puzzle(
            bits, secret_fraction=0.25 + 0.2 * i)
        key_c, steps_c, stored_c = dp_kangaroo(pub, lo, hi,
                                               dp_bits=dp_bits, seed=1)
        key_m, wild_m, total_m, stored_m = mirror_dp_kangaroo(
            pub, lo, hi, dp_bits=dp_bits)
        rows.append({"instance": i,
                     "classic_total_steps": steps_c,
                     "classic_stored": stored_c,
                     "mirror_wild_steps": wild_m,
                     "mirror_total_steps": total_m,
                     "mirror_stored": stored_m,
                     "solved": key_m == secret and key_c == secret})
    return rows
