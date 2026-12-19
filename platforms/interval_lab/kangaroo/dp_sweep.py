"""Distinguished-point parameter sweep.

dp_bits controls the DP density (1 in 2^dp_bits points is
stored): more bits means less memory and fewer table lookups,
but the wild herd walks further past the collision before a
DP reports it. This sweep measures steps and stored points
across the dial so the trade-off is data, not folklore.
"""
from platforms.interval_lab.kangaroo.dp_kangaroo import dp_kangaroo
from platforms.interval_lab.solvers.solvers import make_lab_puzzle


def dp_sweep(bits: int = 22, dp_values=(2, 4, 6, 8)) -> list:
    secret, pub, lo, hi = make_lab_puzzle(bits)
    rows = []
    for dp_bits in dp_values:
        found, steps, dps = dp_kangaroo(pub, lo, hi, dp_bits=dp_bits)
        rows.append({"dp_bits": dp_bits, "solved": found == secret,
                     "steps": steps, "points_stored": dps})
    return rows
