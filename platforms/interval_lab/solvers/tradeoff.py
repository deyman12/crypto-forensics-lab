"""Tuned BSGS: the baby-step size m trades memory against
giant-step count. Total work is minimized near m = sqrt(width),
which this module measures instead of asserting.
"""
import sys

from labcore import ROOT
from labcore.bench import timed
from labcore.crypto import G, point_add, point_mul

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import make_lab_puzzle, point_sub  # noqa: E402


def bsgs_tuned(pub, lo, hi, m: int):
    """BSGS with an explicit baby-step table size m.

    Returns (key_or_None, operations, memory_entries).
    """
    width = hi - lo
    babies = {}
    cur = None
    for j in range(m):
        babies[cur] = j
        cur = point_add(cur, G)
    target = point_sub(pub, point_mul(lo))
    step = point_mul(m)
    cur = target
    giant_steps = width // m + 2
    for i in range(giant_steps):
        if cur in babies:
            k = lo + i * m + babies[cur]
            if k < hi and point_mul(k) == pub:
                return k, m + i, m
        cur = point_sub(cur, step)
    return None, m + giant_steps, m


def tradeoff_rows(bits: int = 22, m_values=(512, 2048, 8192)) -> list:
    secret, pub, lo, hi = make_lab_puzzle(bits)
    rows = []
    for m in m_values:
        (found, ops, mem), dt = timed(bsgs_tuned, pub, lo, hi, m)
        rows.append({"m": m, "solved": found == secret, "ops": ops,
                     "memory": mem, "seconds": round(dt, 3)})
    return rows
