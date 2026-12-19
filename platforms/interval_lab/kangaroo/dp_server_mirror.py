"""The van Oorschot-Wiener server, with canonical storage.

Round 19's DP server stored tame distinguished points as
they arrived. Round 21 showed the mirror trick belongs in
storage, not in the walk. This module combines them: the
(single-process simulation of the) server stores canonical
representatives of tame DPs, so a wild DP that lands on the
mirror of a tame trail also collides. Both exponent signs
are tried at lookup, as in the mirror DP solver.
"""
import random
import sys

from labcore import ROOT
from labcore.crypto import G, N, P, point_add, point_mul

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import make_lab_puzzle  # noqa: E402

JUMPS = 64


def _canon(pt):
    x, y = pt
    return (x, y) if y % 2 == 0 else (x, P - y)


def _neg(pt):
    return (pt[0], P - pt[1])


def mirror_server_solve(pub, lo, hi, dp_bits=4, seed=1):
    """Returns (key, wild_steps, stored) or (None, steps,
    stored). Simulated server: tame DPs stream into a dict
    keyed by canonical point."""
    rng = random.Random(seed)
    width = hi - lo
    mean = max(2, int(width ** 0.5 / 8))
    jumps = [rng.randrange(1, 2 * mean) for _ in range(JUMPS)]
    jump_pts = [point_mul(j) for j in jumps]

    def step(pt, dist):
        idx = pt[0] % JUMPS
        return point_add(pt, jump_pts[idx]), dist + jumps[idx]

    server = {}
    # tame herd: from lo, store canonical DPs
    pt, dist = point_mul(lo), lo
    guard = 0
    while len(server) < 400 and guard < width:
        pt, dist = step(pt, dist)
        guard += 1
        if pt[0] % (1 << dp_bits) == 0:
            server[_canon(pt)] = dist
    stored = len(server)
    # wild herd: from pub, canonical lookup, both signs
    pt, dist = pub, 0
    steps = 0
    limit = width * 2
    while steps < limit:
        pt, dist = step(pt, dist)
        steps += 1
        if pt[0] % (1 << dp_bits) == 0:
            canon = _canon(pt)
            if canon in server:
                base = server[canon]
                for cand in (base - dist, base + dist):
                    if lo <= cand < hi and point_mul(cand) == pub:
                        return cand, steps, stored
    return None, steps, stored


def mirror_server_demo(bits: int = 20, dp_bits: int = 4) -> dict:
    secret, pub, lo, hi = make_lab_puzzle(bits, 0.37)
    key, steps, stored = mirror_server_solve(pub, lo, hi,
                                             dp_bits=dp_bits)
    return {"solved": key == secret, "wild_steps": steps,
            "stored": stored}
