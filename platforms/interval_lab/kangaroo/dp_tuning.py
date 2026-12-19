"""Distinguished-point tuning: dp_bits as a function of
width.

The DP Kangaroo's one free knob is dp_bits: more zero bits
mean fewer stored points but a longer expected wait for a
storable collision; fewer mean memory for speed. Every use
so far picked 4 by habit. This module sweeps the knob at
two widths and reports steps, stored points, and the
steps-x-stored product (a rough total-cost proxy) so the
choice becomes a measurement instead of a habit.
"""
import sys

from labcore import ROOT

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import make_lab_puzzle  # noqa: E402

from platforms.interval_lab.kangaroo.dp_kangaroo import dp_kangaroo


def dp_sweep(bits: int = 22, dp_values=(2, 4, 6, 8, 10)) -> list:
    secret, pub, lo, hi = make_lab_puzzle(bits, 0.37)
    rows = []
    for dp in dp_values:
        key, steps, stored = dp_kangaroo(pub, lo, hi, dp_bits=dp,
                                         seed=1)
        rows.append({"dp_bits": dp, "steps": steps,
                     "stored": stored,
                     "cost_proxy": steps * max(1, stored),
                     "solved": key == secret})
    return rows
