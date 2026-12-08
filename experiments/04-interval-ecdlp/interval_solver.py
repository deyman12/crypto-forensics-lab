#!/usr/bin/env python3
"""Experiment 04 - Interval ECDLP: the lab's own mini Bitcoin Puzzle.

The lab creates its OWN puzzle: a private key chosen inside a known
small interval [2^(b-1), 2^b), and only the public key is published
(exactly the situation of Bitcoin Puzzle numbers whose public keys
were revealed, e.g. the multiples of 5).

Two classical interval solvers are implemented and timed:

1. BSGS (baby-step giant-step) - deterministic, ~sqrt(range) time
   and memory.
2. Pollard's Kangaroo (lambda method) - probabilistic, ~sqrt(range)
   group operations with O(1)-ish memory via distinguished points;
   the algorithm family behind Jean-Luc Pons' Kangaroo and
   RetiredCoder's RCKangaroo used on the real puzzle.

Keys here are the lab's. Intervals are tiny (24-30 bits) so pure
Python finishes in seconds; the real Puzzle #71 interval is 2^70
wide with NO public key, which is why it is still unsolved.
"""
import hashlib
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from secp256k1_lab import G, N, point_add, point_mul  # noqa: E402


def point_sub(a, b):
    if b is None:
        return a
    return point_add(a, (b[0], (-b[1]) % 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F))


def bsgs_interval(pub, lo, hi):
    """Find k in [lo, hi) with k*G = pub. Returns (k, operations)."""
    width = hi - lo
    m = math.isqrt(width) + 1
    # baby steps: j*G for j in [0, m)
    babies = {}
    cur = None
    for j in range(m):
        babies[cur] = j
        cur = point_add(cur, G)
    # giant steps: pub - lo*G - i*m*G
    target = point_sub(pub, point_mul(lo))
    step = point_mul(m)
    ops = m
    cur = target
    for i in range(m + 1):
        if cur in babies:
            k = lo + i * m + babies[cur]
            if k < hi and point_mul(k) == pub:
                return k, ops + i
        cur = point_sub(cur, step)
    return None, ops


def kangaroo_interval(pub, lo, hi, seed=1):
    """Simplified Pollard kangaroo with distinguished points.

    Tame herd starts at the top of the interval, wild herd at the
    public key; both take pseudo-random jumps sized by the low bits
    of their x-coordinate. A collision of positions reveals k.
    Teaching version: modest intervals only.
    """
    width = hi - lo
    mean_jump = max(1, math.isqrt(width) // 2)
    # jump table: deterministic sizes with the right average
    jumps = []
    s = seed
    for _ in range(32):
        s = (1103515245 * s + 12345) % (2 ** 31)
        jumps.append((s % (2 * mean_jump)) + 1)
    jump_points = [point_mul(j) for j in jumps]

    def step(pt):
        idx = pt[0] % 32
        return point_add(pt, jump_points[idx]), jumps[idx]

    dp_mask = (1 << max(1, (width.bit_length() // 4))) - 1
    tame_pos = point_mul(hi)
    tame_dist = 0
    table = {}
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

    wild_pos = pub
    wild_dist = 0
    guard = 0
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


def make_lab_puzzle(bits, secret_fraction=0.37):
    lo, hi = 2 ** (bits - 1), 2 ** bits
    secret = lo + int((hi - lo) * secret_fraction)
    return secret, point_mul(secret), lo, hi


def main():
    for bits, solver in ((24, "bsgs"), (30, "bsgs"), (22, "kangaroo")):
        secret, pub, lo, hi = make_lab_puzzle(bits)
        t0 = time.time()
        if solver == "bsgs":
            found, ops = bsgs_interval(pub, lo, hi)
        else:
            found, ops = kangaroo_interval(pub, lo, hi)
        dt = time.time() - t0
        print(f"lab puzzle {bits} bits [{solver}]: secret={secret} "
              f"found={found} match={found == secret} steps~{ops} "
              f"time={dt:.2f}s (brute force would average "
              f"{(hi - lo) // 2:,} keys)")
    print("\nScaling law: interval solvers cost ~sqrt(width).")
    print("24 bits -> ~2^12 steps. 70 bits -> ~2^35 steps with a known")
    print("public key (Kangaroo territory), and the full 2^70 width by")
    print("brute force when there is no public key (Puzzle #71).")


if __name__ == "__main__":
    main()
