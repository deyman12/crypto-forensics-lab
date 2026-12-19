"""Repeatable solver benchmark with per-width summaries."""
from labcore.bench import timed
from labcore.stats import ci95

from platforms.interval_lab.solvers.solvers import bsgs_interval, kangaroo_interval, make_lab_puzzle


def bench_width(bits: int, repeats: int = 2) -> dict:
    rows = {"bsgs": [], "kangaroo": []}
    ok = {"bsgs": 0, "kangaroo": 0}
    for _ in range(repeats):
        secret, pub, lo, hi = make_lab_puzzle(bits)
        (found, steps), dt = timed(bsgs_interval, pub, lo, hi)
        rows["bsgs"].append(dt)
        ok["bsgs"] += int(found == secret)
        secret, pub, lo, hi = make_lab_puzzle(bits)
        (found, steps), dt = timed(kangaroo_interval, pub, lo, hi)
        rows["kangaroo"].append(dt)
        ok["kangaroo"] += int(found == secret)
    summary = {"bits": bits, "width": 2 ** bits}
    for name in rows:
        m, ci = ci95(rows[name])
        summary[name] = {"mean_s": round(m, 3), "ci95_s": round(ci, 3),
                         "solved": ok[name], "repeats": repeats}
    return summary


def bench_widths(widths=(18, 22, 26), repeats: int = 2) -> list:
    return [bench_width(bits, repeats) for bits in widths]
