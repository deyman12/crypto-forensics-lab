"""Multi-start LLL with randomized unimodular preconditioning.

At the feasibility frontier (2^240, 17 signatures), plain LLL
is a lottery: it succeeds on some instances and not others.
Re-running LLL on a randomly re-based copy of the same lattice
(row_i += +/- row_j operations, which preserve the lattice)
draws a new ticket. Measured on frontier instances: restarts
rescue roughly one in three plain failures, at ~10-15 s per
draw in exact arithmetic. This module makes the lottery
explicit and countable rather than anecdotal.
"""
import random
import sys

from labcore import ROOT

from platforms.signature_forensics.round_014.fastlattice import lll_fast

sys.path.insert(0, str(ROOT / "experiments" / "13-hnp-lattice"))
import hnp_lattice as _exp13  # noqa: E402


def attempt_multistart(sigs, bound, restarts=2, seed=1):
    """Returns (outcome, key_or_None) where outcome is 'lll',
    'restart k', or None."""
    _exp13.B = bound
    basis = _exp13.build_lattice(sigs)
    reduced = lll_fast(basis)
    key = _exp13.extract_key(reduced, sigs)
    if key is not None:
        return "lll", key
    rng = random.Random(seed)
    n = len(basis)
    for r in range(restarts):
        b = [row[:] for row in basis]
        for _ in range(2 * n):
            i, j = rng.randrange(n), rng.randrange(n)
            if i == j:
                continue
            c = rng.choice((-1, 1))
            b[i] = [x + c * y for x, y in zip(b[i], b[j])]
        reduced = lll_fast(b)
        key = _exp13.extract_key(reduced, sigs)
        if key is not None:
            return f"restart {r + 1}", key
    return None, None
