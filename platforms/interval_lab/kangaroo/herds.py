"""Three herds: does a second wild herd buy wall-clock time?

The mirror Kangaroo runs one tame and one wild herd. This
module adds a second wild herd starting half an interval
ahead (its exponent bookkeeping carries the offset), with
all herds advancing round-robin in one process, a model of
parallel execution. The accounting separates the two
currencies: total steps (sum across herds, what energy
costs) and wall steps (the longest herd's walk, what time
costs). Expectation: wall steps fall, total steps rise,
parallelism trades work for time, it does not create
efficiency. Measured on shared instances.
"""
import sys

from labcore import ROOT
from labcore.crypto import N, P, point_add, point_mul

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import kangaroo_interval, make_lab_puzzle  # noqa: E402

from platforms.interval_lab.kangaroo.negation2 import _canon, _tables


def three_herd(pub, lo, hi):
    width = hi - lo
    jumps, jump_points = _tables(width)
    dp_mask = (1 << max(1, width.bit_length() // 4)) - 1

    pos, dist = point_mul(hi), 0
    table = {}
    tame_steps = 0
    while dist < 2 * width:
        if pos[0] & dp_mask == 0:
            can, flipped = _canon(pos)
            table[can] = -(hi + dist) if flipped else hi + dist
        idx = pos[0] % 32
        pos = point_add(pos, jump_points[idx])
        dist += jumps[idx]
        tame_steps += 1

    offset = width // 2
    herds = [
        {"pos": pub, "t": 0, "steps": 0, "done": False},
        {"pos": point_add(pub, point_mul(offset)), "t": offset,
         "steps": 0, "done": False},
    ]
    max_wall = 6 * width
    while True:
        for h in herds:
            if h["done"]:
                continue
            if h["pos"][0] & dp_mask == 0:
                can, _ = _canon(h["pos"])
                if can in table:
                    v = table[can]
                    for cand in ((v - h["t"]) % N, (-v - h["t"]) % N):
                        if lo <= cand < hi and point_mul(cand) == pub:
                            wall = max(x["steps"] for x in herds)
                            total = tame_steps + sum(
                                x["steps"] for x in herds)
                            return cand, wall, total
            idx = h["pos"][0] % 32
            h["pos"] = point_add(h["pos"], jump_points[idx])
            h["t"] += jumps[idx]
            h["steps"] += 1
            if h["t"] > max_wall:
                h["done"] = True
        if all(h["done"] for h in herds):
            wall = max(x["steps"] for x in herds)
            return None, wall, tame_steps + sum(
                x["steps"] for x in herds)


def compare_herds(bits: int = 22, instances: int = 3) -> list:
    rows = []
    for i in range(instances):
        secret, pub, lo, hi = make_lab_puzzle(
            bits, secret_fraction=0.25 + 0.2 * i)
        _, classic = kangaroo_interval(pub, lo, hi, seed=3 + i)
        found, wall, total = three_herd(pub, lo, hi)
        rows.append({"instance": i, "classic_wild_steps": classic,
                     "three_herd_wall_steps": wall,
                     "solved": found == secret})
    return rows
