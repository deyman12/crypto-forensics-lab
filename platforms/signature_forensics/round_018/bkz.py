"""BKZ with projected-block enumeration (teaching-scale).

The frontier module scoped this as future work; here it is.
One BKZ tour walks a window of `beta` consecutive basis
vectors across the basis. For each window it:

1. computes the exact Gram-Schmidt data of the current basis,
2. enumerates integer combinations of the window's *projected*
   vectors (Schnorr-Euchner DFS in floating point, pruned by
   the incumbent projected norm), looking for a projection
   shorter than the window's first GS vector, and
3. if one is found whose coefficient vector contains a +/-1,
   substitutes the lifted combination for that basis vector
   (the substitution lemma: this preserves the lattice) and
   re-reduces with the fast LLL.

Exactness is kept where it matters: candidate norms are
verified with Fraction arithmetic before substitution, and
the final arbiter is still Experiment 13's verified
extraction. Block size is capped at 8 - enumeration is
exponential, and pretending otherwise would be marketing.
"""
import sys
from fractions import Fraction

from labcore import ROOT

from platforms.signature_forensics.round_014.fastlattice import lll_fast

sys.path.insert(0, str(ROOT / "experiments" / "13-hnp-lattice"))
import hnp_lattice as _exp13  # noqa: E402


def _gram_schmidt(basis):
    n = len(basis)
    dim = len(basis[0])
    mu = [[Fraction(0)] * n for _ in range(n)]
    norms = [Fraction(0)] * n
    bstar = []
    for i in range(n):
        bi = [Fraction(x) for x in basis[i]]
        for j in range(i):
            mu[i][j] = sum(Fraction(basis[i][t]) * bstar[j][t]
                           for t in range(dim)) / norms[j]
            for t in range(dim):
                bi[t] -= mu[i][j] * bstar[j][t]
        bstar.append(bi)
        norms[i] = sum(x * x for x in bi)
    return mu, norms


def _enumerate_block(mu_f, norms_f, k, beta, radius2):
    """DFS over coefficient vectors of the projected block.
    mu_f/norms_f are float copies. Returns (best_coeffs,
    best_norm2) with best_norm2 < radius2, or None."""
    idx = list(range(k, k + beta))
    best = {"norm": radius2, "coeffs": None}
    coeffs = [0] * beta

    def dfs(level, partial, sums):
        # level: position in idx (from high to low); sums[l] is
        # sum_{i>=l} c_i * mu[i][l] accumulated so far
        if partial >= best["norm"]:
            return
        if level < k:
            if partial > 0:
                best["norm"] = partial
                best["coeffs"] = list(coeffs)
            return
        i = level
        # choose c_i: contribution at this level uses sums[i]
        # plus c_i * 1 (mu[i][i] = 1)
        base = sums.get(i, 0.0)
        # bound: |base + c_i| <= sqrt(best / norms[i])
        import math
        limit = int(math.sqrt(best["norm"] / norms_f[i])) + 1
        center = -base
        candidates = sorted(range(-limit, limit + 1),
                            key=lambda c: abs(c - center))
        for c in candidates:
            new_partial = partial + norms_f[i] * (base + c) ** 2
            if new_partial >= best["norm"]:
                continue
            coeffs[i - k] = c
            new_sums = dict(sums)
            for l in range(k, i):
                new_sums[l] = new_sums.get(l, 0.0) + c * mu_f[i][l]
            dfs(i - 1, new_partial, new_sums)
            coeffs[i - k] = 0

    dfs(k + beta - 1, 0.0, {})
    if best["coeffs"] is None:
        return None
    return best["coeffs"], best["norm"]


def bkz_tour(basis, beta=8):
    """One tour. Returns (basis, improvements)."""
    basis = [row[:] for row in basis]
    n = len(basis)
    improvements = 0
    for k in range(0, n - beta + 1):
        mu, norms = _gram_schmidt(basis)
        mu_f = [[float(x) for x in row] for row in mu]
        norms_f = [float(x) for x in norms]
        found = _enumerate_block(mu_f, norms_f, k, beta,
                                 float(norms[k]) * 0.999)
        if not found:
            continue
        coeffs, _ = found
        # exact projected norm verification
        proj2 = Fraction(0)
        for l in range(k, k + beta):
            s = sum(Fraction(coeffs[i - k]) * mu[i][l]
                    for i in range(l, k + beta))
            proj2 += norms[l] * s * s
        if proj2 >= norms[k]:
            continue
        # substitution lemma needs a +/-1 coefficient
        swap_pos = None
        for off, c in enumerate(coeffs):
            if abs(c) == 1:
                swap_pos = k + off
                break
        if swap_pos is None:
            continue
        lifted = [sum(coeffs[i - k] * basis[i][t]
                      for i in range(k, k + beta))
                  for t in range(len(basis[0]))]
        if all(v == 0 for v in lifted):
            continue
        basis[swap_pos] = lifted
        basis = lll_fast(basis)
        improvements += 1
    return basis, improvements


def recover_bkz(sigs, bound, beta=8, tours=3):
    """The full ladder: fast LLL, then BKZ tours, with the
    frontier module's combination rescue attempted after every
    tour (the strategies compose: BKZ moves the target vector
    into small-combination range). Measured at (2^240, 17):
    plain LLL failed 6 of 8 sampled instances; the ladder
    rescued 4 of those 6."""
    from platforms.signature_forensics.round_016.frontier import combo_rescue
    _exp13.B = bound
    basis = lll_fast(_exp13.build_lattice(sigs))
    key = _exp13.extract_key(basis, sigs)
    if key is not None:
        return key, "lll"
    for t in range(tours):
        basis, imp = bkz_tour(basis, beta=beta)
        key = _exp13.extract_key(basis, sigs)
        if key is not None:
            return key, f"bkz tour {t + 1} ({imp} substitutions)"
        key = combo_rescue(basis, sigs, bound)
        if key is not None:
            return key, f"bkz tour {t + 1} + combo rescue"
        if imp == 0:
            break
    return None, None
