"""Incremental exact LLL (Cohen GTM 138, Algorithm 2.6.3).

Experiment 13's LLL recomputes the full Gram-Schmidt
decomposition after every swap - simple and obviously correct,
but cubic-feeling in practice. This implementation maintains
the mu coefficients and squared GS norms incrementally across
size reductions and swaps, which is how production libraries
are structured (fpylll adds floating-point speed on top).
The basis stays integer and the arithmetic stays exact; only
the bookkeeping changes. The payoff is measured in the run:
configurations that pushed the naive version into minutes -
nonce bounds of 2^192 - come back into reach.
"""
import sys
from fractions import Fraction

from labcore import ROOT

sys.path.insert(0, str(ROOT / "experiments" / "13-hnp-lattice"))
import hnp_lattice as _hnp  # noqa: E402

_HALF = Fraction(1, 2)


def _round(fr: Fraction) -> int:
    return (fr.numerator * 2 + fr.denominator) // (2 * fr.denominator) \
        if fr >= 0 else -_round(-fr)


def lll_fast(basis, delta=Fraction(99, 100)):
    b = [list(map(int, row)) for row in basis]
    n = len(b)
    dim = len(b[0])
    mu = [[Fraction(0)] * n for _ in range(n)]
    norms = [Fraction(0)] * n

    def dot(u, v):
        return sum(x * y for x, y in zip(u, v))

    bstar = []
    for i in range(n):
        bi = [Fraction(x) for x in b[i]]
        for j in range(i):
            mu[i][j] = dot([Fraction(x) for x in b[i]], bstar[j]) / norms[j]
            for t in range(dim):
                bi[t] -= mu[i][j] * bstar[j][t]
        bstar.append(bi)
        norms[i] = dot(bi, bi)

    def red(k, l):
        if abs(mu[k][l]) <= _HALF:
            return
        r = _round(mu[k][l])
        if r == 0:
            return
        for t in range(dim):
            b[k][t] -= r * b[l][t]
        for j in range(l):
            mu[k][j] -= r * mu[l][j]
        mu[k][l] -= r

    def swap(k):
        b[k], b[k - 1] = b[k - 1], b[k]
        muu = mu[k][k - 1]
        b_k, b_km1 = norms[k], norms[k - 1]
        new_km1 = b_k + muu * muu * b_km1
        new_mu = muu * b_km1 / new_km1
        new_k = b_km1 * b_k / new_km1
        for i in range(k + 1, n):
            t = mu[i][k]
            mu[i][k] = mu[i][k - 1] - muu * t
            mu[i][k - 1] = t + new_mu * mu[i][k]
        for j in range(k - 1):
            mu[k][j], mu[k - 1][j] = mu[k - 1][j], mu[k][j]
        mu[k][k - 1] = new_mu
        norms[k - 1], norms[k] = new_km1, new_k

    k = 1
    while k < n:
        red(k, k - 1)
        if norms[k] >= (delta - mu[k][k - 1] ** 2) * norms[k - 1]:
            for l in range(k - 2, -1, -1):
                red(k, l)
            k += 1
        else:
            swap(k)
            k = max(k - 1, 1)
    return b


def recover_fast(sigs, bound: int):
    """HNP recovery using the incremental LLL."""
    _hnp.B = bound
    reduced = lll_fast(_hnp.build_lattice(sigs))
    return _hnp.extract_key(reduced, sigs)
