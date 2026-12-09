"""Multi-target BSGS: one baby-step table, many keys.

Interval solvers so far price one target at a time. Real
searches (a puzzle range with several funded keys, an audit
with many related addresses) face many targets in the same
interval. BSGS amortizes: the baby-step table is built once
and reused for every target; only the giant-step walk is
per-target. Measured on shared instances against solving
each target independently.
"""
import math
import sys

from labcore import ROOT
from labcore.crypto import G, point_add, point_mul

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import bsgs_interval, make_lab_puzzle  # noqa: E402


def _neg(pt):
    from labcore.crypto import P
    return (pt[0], P - pt[1])


def bsgs_multi(pubs, lo, hi):
    """Solves every pub in [lo, hi) with a shared table.
    Returns (solutions dict pub->key, total_ops)."""
    width = hi - lo
    m = math.isqrt(width) + 1
    table = {}
    ops = 0
    # baby steps: j*G for j in [0, m); infinity represented as None
    table[None] = 0
    cur = G
    for j in range(1, m):
        table[cur] = j
        cur = point_add(cur, G)
        ops += 1
    factor = point_mul(m)
    neg_factor = _neg(factor)
    solutions = {}
    for pub in pubs:
        # gamma = pub - lo*G - i*m*G
        gamma = point_add(pub, _neg(point_mul(lo)))
        i = 0
        while True:
            if gamma in table:
                k = lo + i * m + table[gamma]
                if k < hi and point_mul(k) == pub:
                    solutions[pub] = k
                    break
            gamma = point_add(gamma, neg_factor)
            i += 1
            ops += 1
            if i > m + 2:
                break
    return solutions, ops


def compare_multitarget(bits: int = 22, targets: int = 4) -> dict:
    pubs, secrets = [], []
    for i in range(targets):
        secret, pub, lo, hi = make_lab_puzzle(
            bits, secret_fraction=0.15 + 0.2 * i)
        pubs.append(pub)
        secrets.append(secret)
    solutions, multi_ops = bsgs_multi(pubs, lo, hi)
    solved_multi = all(solutions.get(p) == s
                       for p, s in zip(pubs, secrets))
    single_ops = 0
    for pub in pubs:
        _, ops = bsgs_interval(pub, lo, hi)
        single_ops += ops
    return {"targets": targets, "multi_ops": multi_ops,
            "single_ops_total": single_ops,
            "per_target_multi": multi_ops // targets,
            "per_target_single": single_ops // targets,
            "solved": solved_multi}
