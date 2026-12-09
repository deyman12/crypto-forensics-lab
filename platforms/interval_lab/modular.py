"""Kangaroo with partial key information: the key is
known modulo m.

Partial information about a key - a leaked residue, a
structural constraint from a flawed generator - shrinks
the search in a structured way. If k = r (mod m) inside
[lo, hi), only every m-th candidate is possible. A
Kangaroo whose jump set consists of multiples of m walks
the residue class directly: the effective interval is
m times smaller and the expected cost falls by ~sqrt(m).

Measured against the classic solver on the same instance.
"""
import sys

from labcore import ROOT
from labcore.crypto import G, point_add, point_mul

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import kangaroo_interval, make_lab_puzzle  # noqa: E402


def kangaroo_mod(pub, lo, hi, residue, modulus, seed=1):
    """Solves k in [lo, hi) with k % modulus == residue.
    Walks start at the first number >= lo in the class and
    jump by multiples of the modulus."""
    import random
    rng = random.Random(seed)
    start = lo + (residue - lo) % modulus
    width = hi - start
    jumps_count = 32
    mean = max(modulus, int(width ** 0.5 / 4))
    jumps = []
    for _ in range(jumps_count):
        j = rng.randrange(1, 2 * mean // modulus + 1) * modulus
        jumps.append(j)
    jump_pts = [point_mul(j) for j in jumps]

    def step(pt, dist):
        idx = pt[0] % jumps_count
        return point_add(pt, jump_pts[idx]), dist + jumps[idx]

    tame = {}
    pt, dist = point_mul(start), start
    steps = 0
    class_width = max(1, width // modulus)
    tame_target = int(class_width ** 0.5) * 6
    limit = int(class_width ** 0.5) * 40
    while steps < tame_target:
        pt, dist = step(pt, dist)
        steps += 1
        tame[pt] = dist
    # wild: from pub backwards by the same jump set; dist
    # accumulates the *negative* of the subtracted jumps, so
    # a collision at point X gives k = tame[X] - dist.
    pt, dist = pub, 0
    wild_steps = 0
    while wild_steps < limit:
        if pt in tame:
            k = tame[pt] - dist
            if lo <= k < hi and k % modulus == residue \
                    and point_mul(k) == pub:
                return k, wild_steps, steps
        idx = pt[0] % jumps_count
        pt = point_add(pt, _neg(jump_pts[idx]))
        dist -= jumps[idx]
        wild_steps += 1
    return None, wild_steps, steps


def _neg(pt):
    from labcore.crypto import P
    return (pt[0], P - pt[1])


def modular_demo(bits: int = 22, modulus: int = 7) -> dict:
    secret, pub, lo, hi = make_lab_puzzle(bits, 0.37)
    residue = secret % modulus
    key, wild, tame_steps = kangaroo_mod(pub, lo, hi, residue, modulus)
    _k2, classic_ops = kangaroo_interval(pub, lo, hi)
    return {"solved": key == secret, "modulus": modulus,
            "wild_steps": wild, "tame_steps": tame_steps,
            "total_ops": wild + tame_steps,
            "classic_ops": classic_ops}
