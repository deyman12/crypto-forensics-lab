"""The HNP feasibility frontier, mapped honestly.

For a nonce bound of 2^u, each signature leaks about (256 - u)
bits of information about the key. Recovery needs the total
to clear 256 bits with margin for the lattice's approximation
factor:

- (2^240, 12 signatures): 192 leaked bits - impossible in
  principle; no reduction algorithm can fix arithmetic.
- (2^240, 17): 272 leaked bits - feasible in principle, but
  plain LLL succeeds only sometimes; a small-combination
  rescue over the reduced basis recovers some failures.
- (2^240, 20) and below-bound configurations: LLL succeeds
  reliably.

Beyond the LLL frontier sits BKZ with projected-block
enumeration - implemented in Round 18 (bkz.py, beta <= 8) and
composed with this module's rescue in the recovery ladder.
This module measures the frontier instead of asserting it.
"""
import itertools
import secrets
import sys

from labcore import ROOT
from labcore.crypto import N

from platforms.signature_forensics import hnp
from platforms.signature_forensics.round_014.fastlattice import lll_fast

sys.path.insert(0, str(ROOT / "experiments" / "13-hnp-lattice"))
import hnp_lattice as _exp13  # noqa: E402


def _check(vec, sigs, bound):
    m = len(sigs)
    if any(vec[j] % N != 0 for j in range(m)):
        return None
    ks = [vec[j] // N for j in range(m)]
    if any(abs(k) >= bound for k in ks):
        return None
    t = [r * pow(s, -1, N) % N for r, s, _ in sigs]
    u = [z * pow(s, -1, N) % N for _, s, z in sigs]
    d = ((ks[0] - u[0]) * pow(t[0], -1, N)) % N
    if all((t[j] * d + u[j]) % N == ks[j] % N
           and (t[j] * d + u[j]) % N < bound for j in range(m)):
        return d
    return None


def combo_rescue(reduced, sigs, bound):
    """Search +-1 combinations of up to 3 reduced rows for the
    target vector the plain extraction missed."""
    n = len(reduced)
    for size in (2, 3):
        for combo in itertools.combinations(range(n), size):
            for signs in itertools.product((1, -1), repeat=size):
                vec = [sum(s * reduced[i][j] for i, s in zip(combo, signs))
                       for j in range(n)]
                d = _check(vec, sigs, bound)
                if d is not None:
                    return d
    return None


def attempt(priv, sigs, bound):
    """Returns 'lll', 'rescue', or None."""
    _exp13.B = bound
    reduced = lll_fast(_exp13.build_lattice(sigs))
    if _exp13.extract_key(reduced, sigs) == priv:
        return "lll"
    if combo_rescue(reduced, sigs, bound) == priv:
        return "rescue"
    return None


def frontier(configs=((224, 9), (232, 12), (240, 17), (240, 20)),
             trials=2) -> list:
    rows = []
    for bits, m in configs:
        outcomes = []
        for t in range(trials):
            priv = secrets.randbelow(N - 1) + 1
            sigs = hnp.make_biased_signatures(
                priv, m, 2 ** bits, label=f"frontier-{bits}-{m}-{t}")
            outcomes.append(attempt(priv, sigs, 2 ** bits))
        rows.append({
            "bound_bits": bits, "signatures": m,
            "leaked_bits_total": m * (256 - bits),
            "lll": outcomes.count("lll"),
            "rescue": outcomes.count("rescue"),
            "failed": outcomes.count(None),
            "trials": trials,
        })
    return rows
