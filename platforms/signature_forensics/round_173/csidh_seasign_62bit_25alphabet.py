"""SeaSign at a 25^14 challenge space with exact class-group data, R = 80, A = 66 (Round 173).

This module scales the Round 172 SeaSign
(platforms/signature_forensics/csidh_seasign_62bit_23alphabet.py)
on the challenge axis again, this time by widening the
challenge alphabet from 23-ary to 25-ary: the challenge is
now a vector in {-12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}^14,
i.e. 25^14 = 37,252,902,984,619,140,625 challenges (~65.01 bits
of entropy), 3.2x the 23^14 = 11,592,836,324,538,749,809 of
Round 172, 11.5x the 21^14 = 3,243,919,932,521,508,681 of
Round 171, 46.6x the 19^14 = 799,006,685,782,884,121 of
Round 170, 221.2x the 17^14 = 168,377,826,559,400,929 of
Round 169, 1,276.1x the 15^14 = 29,192,926,025,390,625 of
Round 168, 9,461.4x the 13^14 = 3,937,376,385,699,289 of
Round 167, 98,098.5x the 11^14 = 379,749,833,583,241 of
Round 166, 1,628,414.6x the 9^14 = 22,876,792,454,961 of
Round 165, 6,103,515,625.0x the 5^14 = 6,103,515,625 of
Round 161, and 152,587,890,625.0x the 5^12 = 244,140,625 of
Rounds 159/160. A forger guessing the challenge, or a
rewinding argument that must enumerate challenges, now
faces 3.2x as many possibilities as in Round 172, and
the Fiat-Shamir soundness error per round drops from
1/11592836324538749809 to 1/37252902984619140625. (Still far
from production SeaSign, which targets ~128 bits of
challenge entropy; see the disclosures at the end of
this docstring.)

Why 25^14 is viable, and what the widening costs. The
alphabet widening is only possible because the rejection
window widens with it. The secret is sk in [-2, 2]^14 and
the challenge digit now reaches 12, so the widest possible
shift is |e_i - sk_i| <= 12 + 2 = 14, and exact uniformity
of the accepted response requires R - A = 14 (was 13 at
23-ary). Three (R, A) pairs satisfy R - A = 14:

- Keeping R = 73 would force A = 59, giving acceptance
  (119/147)^14 ~= 0.0519, about 19.3 trials per signature.
- Raising R to 76 with A = 62 gives acceptance
  (125/153)^14 ~= 0.0590, about 16.9 trials per signature,
  but keeps the accepted response range at 125 values.
- Raising R to 80 with A = 66 gives acceptance
  (133/161)^14 ~= 0.0689, about 14.5 trials per signature,
  with the accepted response range at 133 values.

This module takes the third pair, (R, A) = (80, 66),
the choice fixed by the Round 173 task: it gives the best
acceptance of the three (about 14.5 trials per signature
instead of 16.9 or 19.3), and the price is paid only in a
wider response box (133 values instead of 121) and a wider
randomness support (161 values instead of 147). The price
is small in isogeny steps too: mean |r_i| is 40.2 at
R = 80 vs 36.7 at R = 73, about 10% more steps per
commitment, so a signature still costs roughly 52 s and
the staged batch of 45 signatures roughly 39 minutes.

Note on the brief figure: the Round 173 task brief states
an expected acceptance of about 0.0607 (about 16.5 trials
per signature), but that figure does not follow from its
own formula: (133/161)^14 = 0.0689, about 14.5 trials per
signature, which also matches the Round 172 docstring
prediction of 0.0689 for this step. The module computes
the expected acceptance from R and A, so 0.0689 is the
value the staged measurement is compared against, and
the discrepancy is recorded in the round report.

Validation against the exact class data. The same prime
is reused, p = 2982653664078908819, with the same exact
Round 163 class-group data as Rounds 164-172:

- Exact acting-group order (discriminant -4p):
  h_floor = 3,614,993,613 = 3^2 * 7 * 11 * 71 * 73471,
  cyclic.
- Exact maximal-order class number (discriminant -p):
  h_max = 1,204,997,871 = 3 * 7 * 11 * 71 * 73471, cyclic.
- Conductor ratio h_floor = 3 * h_max holds exactly.
- The 25^14 challenge space exceeds the true h_floor by
  10,305,108,935.9x (was 3,206,876,018.5x at 23^14) and h_max by
  30,915,326,807.8x.
- The accepted-response box (2A+1)^14 = 133^14 ~=
  5.42 x 10^29 exceeds the true h_floor by ~1.50 x 10^20,
  so the commitment heuristic (accepted randomness covers
  the class group many times over) holds with the same
  margin class as Round 172.

Ideal-order-aware parameter choice. The fourteen
prime-ideal orders are unchanged from Rounds 164-172
(same prime, same ideals). The smallest order is still
[l_47] = 36,515,087 = h_floor / 99 (~2^25.1), which is
1,460,603.5x the 25-value challenge alphabet, 274,549.5x the
133-value response range, and 7,303,017x the 5-value secret
space, so no coordinate is degenerate. Nine of the
fourteen ideals have full order h_floor and each
generates the whole acting group on its own. The
smallest order remains the binding constraint on any
future alphabet widening, but no alphabet choice in
this module approaches it: even a 27-ary alphabet
(27 values per coordinate) would sit far below it.

Rejection sampling, re-derived for 14 positions at
R = 80, A = 66. The secret is sk in [-2, 2]^14, the
randomness is r in [-80, 80]^14, the challenge is e in
{-12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}^14, and the
response z = r + e - sk is accepted only if every
coordinate lies in [-66, 66]^14. The widest possible
shift is |e_i - sk_i| <= 12 + 2 = 14, so the acceptance
window keeps R - A = 14. For every possible e and sk, the
acceptance window is fully inside the support of
z_i = r_i + e_i - sk_i, so conditional on acceptance
each z_i is exactly uniform over [-66, 66], independent
of sk, e, and the other coordinates. The acceptance
probability is therefore secret-independent and exactly
((2A + 1) / (2R + 1))^14 = (133/161)^14 ~= 0.0689, i.e.
about 14.5 trials per signature. Keeping the 23-ary
alphabet at R = 80, A = 66 would give the same
acceptance with a 23^14 space; the 25-ary alphabet is
what buys the larger space at the same acceptance,
because the wider challenge digit range is exactly
what the wider R - A = 14 window pays for.

Measured costs at this prime (before the staged run).
Round 172 measured 700 trials for 45 signatures (15.6
trials per signature, acceptance 0.0643 against 0.0655
expected), mean sign time 51.4 s, mean verify time
3.2 s, so one trial costs ~3.3 s at this prime on
this VM. At the 25-ary acceptance 0.0689 (~14.5 trials
per signature) and about 10% more steps per commitment,
a signature costs ~14.5 * 3.6 s ~= 52 s and
the staged batch of 45 signatures ~39 minutes;
verification takes ~3.5 s per signature, and the 4-action
key exchange ~0.3 s. The demo therefore does NOT re-sign
the whole batch: it loads the staged artifacts (prime reuse
validation, key exchange, before/after leak statistics,
45 real signatures, synthetic after-statistics, tamper
results) and runs a small live set - one fresh keygen,
two fresh signatures with sign/verify, re-verification
of two staged signatures, and the four tamper tests
live - in well under two minutes.

The isogeny machinery is a self-contained copy of the
Round 172 helpers at the same prime (this module must
not monkey-patch the Round 172 globals); only the
challenge alphabet, the (R, A) pair, and the
sign/verify wrappers are new here. The staged driver
lives in the Round 173 stage directory
(seasign_62bit_25/, NOT /tmp, which VM restarts clear);
each stage writes per-stage JSON plus a log recording
the stage command, seed, input size, and start time,
and stage 3 checkpoints after each signature so a restart
resumes from the last completed signature. The demo loads
the shipped staged artifacts and the Round 163
class-number staged JSON, and runs a small live set.

Remaining toy simplifications, disclosed. The challenge
space is 25^14 = 37252902984619140625 (~65.0 bits), still toy
next to the ~128-bit challenge entropy of production
SeaSign, and the secret/randomness bounds are small.
The class number and the ideal orders are NOT re-derived
here by enumeration - they are loaded from the Round 163
shipped results and re-checked live by divisor search
over the stored prime-ideal forms, which is a check of
the stored orders, not an independent derivation. The
commitment distribution is uniform only up to the
standard SeaSign heuristic: given acceptance, r is
uniform over a secret-shifted box of 133^14 values,
which is ~1.5 x 10^20 times the exact acting-group
order, so the induced distribution on commitment curves
is close to uniform, but exact uniformity is proven
here only for the response, which is what rejection
sampling controls. The challenge hash is plain SHA-256
over "commitment_j|message", as in Rounds 155-161 and
164-172. The next alphabet step, 27-ary at (R, A) =
(87, 72) with R - A = 15 and expected acceptance
(145/175)^14 ~= 0.0719, is viable on the same ideal-order
bound and is the natural Round 174 experiment; the
binding constraint on any alphabet widening stays the
smallest prime-ideal order, 36,515,087.
"""

import hashlib
import json
import math
import os
import random
import sys
import time

P = 2982653664078908819
ELLS = [3, 5, 7, 11, 13, 17, 19, 23, 29, 37, 41, 47, 53, 61]
TWIST_D = 2
E0 = (0, 1, 0)

SK_BOUND = 2
R_BOUND = 80
A_BOUND = 66
CHALLENGE_BASE = 25
CHALLENGE_POSITIONS = len(ELLS)
CHALLENGE_SPACE = CHALLENGE_BASE ** CHALLENGE_POSITIONS
EXPECTED_ACCEPTANCE = ((2 * A_BOUND + 1)
                       / (2 * R_BOUND + 1)) ** len(ELLS)

# Miller-Rabin bases. The seven-base pattern of Rounds
# 158/159 is deterministic only for n < 3474749660383,
# which this 62-bit prime exceeds, so the primality claim
# rests on the first thirteen prime bases 2..41
# (deterministic for n < 3317044064679887385961981).
PRIMALITY_BASES = [2, 3, 5, 7, 11, 13, 17]
PRIMALITY_BASES_EXT = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]

# Exact class-group data at this prime, from the Round 163
# shipped results (csidh_class_number_62bit_staged.json).
# The demo loads that JSON and asserts equality with these
# values; nothing here is re-derived by enumeration.
H_MAX = 1204997871
H_FLOOR = 3614993613
H_MAX_FACTORS = {3: 1, 7: 1, 11: 1, 71: 1, 73471: 1}
H_FLOOR_FACTORS = {3: 2, 7: 1, 11: 1, 71: 1, 73471: 1}
# Prime-ideal orders in the acting group (floor order).
IDEAL_ORDERS_FLOOR = {
    3: 1204997871, 5: 1204997871, 7: 3614993613,
    11: 3614993613, 13: 3614993613, 17: 3614993613,
    19: 516427659, 23: 401665957, 29: 3614993613,
    37: 3614993613, 41: 3614993613, 47: 36515087,
    53: 3614993613, 61: 3614993613}
# Prime-ideal orders in the maximal-order group.
IDEAL_ORDERS_MAX = {
    3: 401665957, 5: 401665957, 7: 1204997871,
    11: 1204997871, 13: 1204997871, 17: 1204997871,
    19: 172142553, 23: 401665957, 29: 1204997871,
    37: 1204997871, 41: 1204997871, 47: 36515087,
    53: 1204997871, 61: 1204997871}

# Round 161 numbers, for the comparison fields in the
# demo (no machinery is shared).
OLD_CHALLENGE_SPACE = 11592836324538749809
OLD_EXPECTED_ACCEPTANCE = 0.0655

# Sanity: the acceptance window must satisfy R - A = 14,
# the maximum possible |e_i - sk_i| with e_i in {-12..12}
# and sk_i in [-2, 2]; otherwise the accepted response
# would not be exactly uniform and secret-independent.
assert R_BOUND - A_BOUND == 14
assert CHALLENGE_BASE // 2 == 12
assert P + 1 == 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 \
    * 37 * 41 * 47 * 53 * 61


def _add(Pt, Qt, c):
    a2, a4, _a6 = c
    if Pt is None:
        return Qt
    if Qt is None:
        return Pt
    x1, y1 = Pt
    x2, y2 = Qt
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if Pt == Qt:
        lam = ((3 * x1 * x1 + 2 * a2 * x1 + a4)
               * pow(2 * y1, -1, P)) % P
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, P)) % P
    x3 = (lam * lam - a2 - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def _mul(k, Pt, c):
    R = None
    while k:
        if k & 1:
            R = _add(R, Pt, c)
        Pt = _add(Pt, Pt, c)
        k >>= 1
    return R


def _find_point(c, rng):
    a2, a4, a6 = c
    while True:
        x = rng.randrange(P)
        rhs = (x ** 3 + a2 * x * x + a4 * x + a6) % P
        if rhs != 0 and pow(rhs, (P - 1) // 2, P) == 1:
            return (x, pow(rhs, (P + 1) // 4, P))


def _j_invariant(c):
    a2, a4, a6 = c
    inv3 = pow(3, -1, P)
    ap = (a4 - a2 * a2 * inv3) % P
    bp = (a6 - a2 * a4 * inv3
          + 2 * a2 ** 3 * pow(27, -1, P)) % P
    den = (4 * ap ** 3 + 27 * bp * bp) % P
    if den == 0:
        return None
    return (1728 * 4 * ap ** 3 * pow(den, -1, P)) % P


def _solve3(rows):
    M = [r[:] for r in rows]
    n = 3
    for col in range(n):
        piv = next((r for r in range(col, n)
                    if M[r][col] % P != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, P)
        M[col] = [(v * inv) % P for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] % P != 0:
                f = M[r][col]
                M[r] = [(M[r][k] - f * M[col][k]) % P
                        for k in range(n + 1)]
    return [M[i][n] for i in range(n)]


def _isogeny(c, Pt, ell, rng):
    import itertools
    G = [None]
    Q = Pt
    for _ in range(ell - 1):
        G.append(Q)
        Q = _add(Q, Pt, c)

    def phi(R):
        xs = 0
        ys = 0
        for S in G:
            T = _add(R, S, c)
            if T is None:
                return None
            xs = (xs + T[0]) % P
            ys = (ys + T[1]) % P
        return (xs, ys)

    imgs = []
    tries = 0
    while len(imgs) < 3 and tries < 50:
        R = _find_point(c, rng)
        T = phi(R)
        if T is not None:
            imgs.append(T)
        tries += 1
    if len(imgs) < 3:
        return None
    for combo in itertools.combinations(range(len(imgs)), 3):
        rows = []
        for i in combo:
            X, Y = imgs[i]
            rows.append([X * X % P, X, 1,
                         (Y * Y - X ** 3) % P])
        sol = _solve3(rows)
        if sol is None:
            continue
        A2, A4, A6 = sol
        if not all((Y * Y - (X ** 3 + A2 * X * X + A4 * X + A6))
                   % P == 0 for X, Y in imgs):
            continue
        good = True
        for _ in range(3):
            R = _find_point(c, rng)
            T = phi(R)
            if T is None:
                continue
            X, Y = T
            if (Y * Y - (X ** 3 + A2 * X * X + A4 * X + A6)) % P:
                good = False
                break
        if good:
            return (A2, A4, A6)
    return None


def _torsion_point(c, ell, rng):
    for _ in range(20):
        R = _find_point(c, rng)
        Q = _mul((P + 1) // ell, R, c)
        if Q is not None and _mul(ell, Q, c) is None:
            return Q
    return None


def _twist(c, d):
    a2, a4, a6 = c
    return ((d * a2) % P, (d * d * a4) % P,
            (d ** 3 * a6) % P)


def _apply_ell(c, ell, direction, rng):
    if direction > 0:
        Q = _torsion_point(c, ell, rng)
        if Q is None:
            return None
        return _isogeny(c, Q, ell, rng)
    ct = _twist(c, TWIST_D)
    Q = _torsion_point(ct, ell, rng)
    if Q is None:
        return None
    c2 = _isogeny(ct, Q, ell, rng)
    if c2 is None:
        return None
    return _twist(c2, pow(TWIST_D, -1, P))


def _apply_key(c, exps, rng):
    cur = c
    for ell, e in zip(ELLS, exps):
        for _ in range(abs(e)):
            cur = _apply_ell(cur, ell, 1 if e > 0 else -1, rng)
            if cur is None:
                return None
    return cur


def _is_prime_mr(n, bases):
    """Deterministic Miller-Rabin over the given bases.
    Stdlib-only: no sympy dependency."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _is_prime(n):
    """Primality for this module: the thirteen-base set
    carries the claim (deterministic for
    n < 3317044064679887385961981); the seven-base set is
    reported alongside but does not carry it at 62 bits."""
    return _is_prime_mr(n, PRIMALITY_BASES_EXT)


def _challenge(commitment_j, message):
    """Base-25 challenge: SHA-256 -> integer mod 25^14 ->
    14 base-25 digits mapped to {-12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}."""
    digest = hashlib.sha256(
        f"{commitment_j}|{message}".encode()).digest()
    n = int.from_bytes(digest, "big") % CHALLENGE_SPACE
    e = []
    for _ in range(CHALLENGE_POSITIONS):
        e.append((n % CHALLENGE_BASE) - 12)
        n //= CHALLENGE_BASE
    if all(v == 0 for v in e):
        e[0] = 1
    return e


def _sample_vector(rng, bound):
    while True:
        v = [rng.randint(-bound, bound) for _ in ELLS]
        if any(x != 0 for x in v):
            return v


def _response_stats(values, lo, hi):
    """Pooled response statistics over one coordinate
    range: mean, min, max, value histogram, chi-square
    against the uniform distribution over [lo, hi], and
    the endpoint probabilities."""
    n = len(values)
    width = hi - lo + 1
    hist = {v: 0 for v in range(lo, hi + 1)}
    for v in values:
        hist[v] += 1
    expected = n / width
    chi2 = sum((c - expected) ** 2 / expected
               for c in hist.values())
    return {
        "n": n,
        "mean": round(sum(values) / n, 4),
        "min": min(values),
        "max": max(values),
        "hist_min_count": min(hist.values()),
        "hist_max_count": max(hist.values()),
        "chi2_vs_uniform": round(chi2, 2),
        "p_lo": round(hist[lo] / n, 4),
        "p_hi": round(hist[hi] / n, 4),
    }


def _total_variation(counts_a, counts_b):
    """Total-variation distance between two empirical
    distributions given as value -> count dicts."""
    keys = set(counts_a) | set(counts_b)
    na = sum(counts_a.values())
    nb = sum(counts_b.values())
    return round(0.5 * sum(abs(counts_a.get(k, 0) / na
                               - counts_b.get(k, 0) / nb)
                           for k in keys), 4)


def _counts_from_values(values, lo, hi):
    counts = {v: 0 for v in range(lo, hi + 1)}
    for v in values:
        counts[v] += 1
    return counts


# ----------------------------------------------------------------
# SeaSign-style signatures with rejection sampling at the
# 25^14 challenge space, R = 80, A = 66.
#
# Secret key: exponent vector sk in [-SK_BOUND, SK_BOUND]^14.
# Public key: the curve E_pk = [sk]E0 (reported as its
# j-invariant; the curve itself is kept for verification).
# Sign(m): repeat sampling r in [-R_BOUND, R_BOUND]^14 and
#   commitment C = [r]E0, challenge e = H(j(C) || m) in
#   {-12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}^14, response z = r + e - sk,
#   until every coordinate of z lies in [-A_BOUND,
#   A_BOUND]; that accepted signature is returned. The
#   rejection window is what makes the accepted response
#   uniform over [-A_BOUND, A_BOUND]^14, independent of sk
#   (see the module docstring for the exactness argument:
#   R - A = 14 is the maximum possible |e_i - sk_i|).
# Verify(pk, m, sig): recompute e from j(C) and m, then
#   check [z]E_pk == [e]C (equal j-invariants). Correct
#   because [z]E_pk = [z + sk]E0 = [r + e]E0 = [e]C.
# ----------------------------------------------------------------


def seasign_62bit_25alphabet_keygen(rng, secret=None):
    sk = list(secret) if secret is not None \
        else _sample_vector(rng, SK_BOUND)
    pk_curve = _apply_key(E0, sk, rng)
    if pk_curve is None:
        return None
    return {"secret": sk, "public_curve": pk_curve,
            "public_j": _j_invariant(pk_curve)}


def seasign_62bit_25alphabet_sign(keypair, message, rng,
                             max_trials=2000):
    """Sign with rejection sampling at (R, A) = (80, 66).
    Returns the signature dict, including the number of
    trials (commitments) it took; None if no trial was
    accepted within max_trials."""
    sk = keypair["secret"]
    for trial in range(1, max_trials + 1):
        r = _sample_vector(rng, R_BOUND)
        commitment = _apply_key(E0, r, rng)
        if commitment is None:
            continue
        commitment_j = _j_invariant(commitment)
        e = _challenge(commitment_j, message)
        z = [r[i] + e[i] - sk[i] for i in range(len(ELLS))]
        if all(-A_BOUND <= v <= A_BOUND for v in z):
            return {"commitment_curve": commitment,
                    "commitment_j": commitment_j,
                    "challenge": e, "response": z,
                    "trials": trial}
    return None


def seasign_62bit_25alphabet_sign_noreject(keypair, message, rng):
    """Round 155 replica at the 25-ary challenge (no
    rejection sampling), kept only as the leaky baseline
    for the before/after comparison: r in [-2, 2]^14,
    z = r + e - sk with e in {-12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}^14,
    accepted unconditionally."""
    sk = keypair["secret"]
    r = _sample_vector(rng, SK_BOUND)
    commitment = _apply_key(E0, r, rng)
    if commitment is None:
        return None
    commitment_j = _j_invariant(commitment)
    e = _challenge(commitment_j, message)
    z = [r[i] + e[i] - sk[i] for i in range(len(ELLS))]
    return {"commitment_curve": commitment,
            "commitment_j": commitment_j,
            "challenge": e, "response": z}


def seasign_62bit_25alphabet_verify(public_curve, message, sig):
    e = _challenge(sig["commitment_j"], message)
    if e != sig["challenge"]:
        return False
    lhs = _apply_key(public_curve, sig["response"],
                     random.Random(0))
    if lhs is None:
        return False
    rhs = _apply_key(sig["commitment_curve"], e,
                     random.Random(0))
    if rhs is None:
        return False
    return _j_invariant(lhs) == _j_invariant(rhs)


def _sig_from_json(d):
    """Rebuild a signature dict from its staged JSON form
    (curves stored as lists)."""
    return {"commitment_curve": tuple(d["commitment_curve"]),
            "commitment_j": d["commitment_j"],
            "challenge": list(d["challenge"]),
            "response": list(d["response"]),
            "trials": d["trials"]}


def _load_stage(name):
    path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "csidh_seasign_62bit_25alphabet_" + name)
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"staged artifact missing: {path} - run the staged "
            "driver in round173/seasign_62bit_25/ first")
    with open(path) as f:
        return json.load(f)


def _check_factorisation(h, factors):
    """Each factor Miller-Rabin prime (thirteen-base set)
    and the product equals h."""
    prod = 1
    for q_str, e in factors.items():
        q = int(q_str)
        assert _is_prime_mr(q, PRIMALITY_BASES_EXT), q
        assert e >= 1
        prod *= q ** e
    assert prod == h
    return True


def csidh_seasign_62bit_25alphabet_demo() -> dict:
    t0 = time.time()
    assert _is_prime(P), "prime must be prime"
    assert _is_prime_mr(P, PRIMALITY_BASES), \
        "seven-base Miller-Rabin must also pass"
    assert P % 4 == 3, "p must be 3 mod 4"
    assert P % 8 == 3, "p must be 3 mod 8 (twist by 2)"
    assert P + 1 == 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 \
        * 29 * 37 * 41 * 47 * 53 * 61
    base_j = _j_invariant(E0)
    assert base_j == 1728, "base curve j-invariant"
    t_setup = time.time()

    # --- Load the Round 163 exact class-group results and
    # this module's staged artifacts. The heavy work - 45
    # real signatures at ~19 trials each - was done by the
    # restart-safe staged driver; the demo re-checks the
    # staged numbers and runs a small live set below.
    cn_path = os.path.join(
        os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "round_163"),
        "csidh_class_number_62bit_staged.json")
    with open(cn_path) as f:
        cn = json.load(f)
    assert cn["prime"] == P
    h_max = cn["class_number_max_order"]
    h_floor = cn["class_number_floor_order"]
    assert h_max == H_MAX and h_floor == H_FLOOR
    assert _check_factorisation(
        h_max, cn["class_number_max_order_factors"])
    assert _check_factorisation(
        h_floor, cn["class_number_floor_order_factors"])
    assert h_floor == 3 * h_max, "conductor ratio"
    assert {int(k): v for k, v in
            cn["class_number_max_order_factors"].items()} \
        == H_MAX_FACTORS
    assert {int(k): v for k, v in
            cn["class_number_floor_order_factors"].items()} \
        == H_FLOOR_FACTORS
    ideal_floor = {int(k): v for k, v in
                   cn["prime_ideal_orders"].items()}
    ideal_max = {int(k): v for k, v in
                 cn["prime_ideal_orders_max"].items()}
    assert ideal_floor == IDEAL_ORDERS_FLOOR
    assert ideal_max == IDEAL_ORDERS_MAX
    min_ideal_order = min(ideal_floor.values())
    assert min_ideal_order == 36515087
    full_order_count = sum(
        1 for o in ideal_floor.values() if o == h_floor)
    assert full_order_count == 9
    t_class = time.time()

    # --- Live re-derivation of all fourteen prime-ideal
    # orders by divisor search over the stored forms
    # (checks the stored orders; not an independent
    # derivation of the class number).
    from platforms.signature_forensics.sidh_class_group_mumford import (
        _FormGroup)
    grp_max = _FormGroup(-P, (1, 1, (1 + P) // 4))
    grp_floor = _FormGroup(-4 * P, (1, 0, P))
    for ell in ELLS:
        ff = tuple(cn["prime_ideal_form_floor"][str(ell)])
        assert grp_floor.order(ff, h_floor) == ideal_floor[ell], ell
        forms_m = [tuple(f) for f in
                   cn["prime_ideal_forms"][str(ell)]]
        got_m = sorted({grp_max.order(f, h_max) for f in forms_m})
        assert len(got_m) == 1, (ell, got_m)
        assert got_m[0] == ideal_max[ell], ell
    t_ideals = time.time()

    prime_search = _load_stage("prime_search.json")
    assert prime_search["found"]["p"] == P, \
        "staged prime must match this module"
    assert prime_search["exact_class_number"]["acting_group_order"] \
        == h_floor
    assert prime_search["exact_class_number"]["max_order"] == h_max
    kex = _load_stage("stage1_kex.json")
    before = _load_stage("stage2_before.json")
    sigs_stage = _load_stage("stage3_signatures.json")
    after_synth = _load_stage("stage4_after_synth.json")
    tamper_stage = _load_stage("stage5_tamper.json")
    t_load = time.time()

    jAB = kex["key_exchange_shared_j"]
    assert kex["key_exchange_match"], \
        "staged key exchange must agree"
    secrets = {
        "all_minus2": [-2] * 14,
        "all_plus2": [2] * 14,
        "mixed": [2, -2, 1, -1, 0, 2, -2, 1, 0, -1, 2, -1, 2, -1],
    }
    assert sigs_stage["secrets"] == secrets, \
        "staged secrets must match"

    # --- Re-derive the staged leak numbers from the
    # staged counts (checks the staged JSON, not just its
    # summary fields). Every float comparison in this
    # module uses a tolerance, never exact ==: the staged
    # values are rounded to 4 decimals on disk, and
    # re-derived floats can differ by ~1 ULP across
    # Python versions (3.12 sum() uses Neumaier
    # summation, 3.10/3.11 naive), so an exact == on a
    # computed float would fail spuriously on some
    # versions. Integer comparisons (class numbers,
    # j-invariants, counts) still use ==, which is exact.
    def _norm_counts(d):
        return {int(k): v for k, v in d.items()}

    before_counts = {n: _norm_counts(c) for n, c in
                     before["before_counts"].items()}
    tv_before = _total_variation(
        before_counts["all_minus2"],
        before_counts["all_plus2"])
    assert abs(tv_before - before["before_total_variation"]) \
        < 0.001
    after_counts = {n: _norm_counts(c) for n, c in
                    sigs_stage["after_counts"].items()}
    tv_after_real = _total_variation(
        after_counts["all_minus2"],
        after_counts["all_plus2"])
    assert abs(tv_after_real
               - sigs_stage["after_total_variation_real"]) < 0.001
    after_synth_counts = {n: _norm_counts(c) for n, c in
                          after_synth["after_synth_counts"].items()}
    tv_after_synth = _total_variation(
        after_synth_counts["all_minus2"],
        after_synth_counts["all_plus2"])
    assert abs(tv_after_synth
               - after_synth["after_total_variation_synthetic"]) \
        < 0.001
    t_recheck = time.time()

    # --- Live set: one fresh keygen, two fresh signatures
    # (sign + verify), re-verification of two staged
    # signatures, and the four tamper tests live.
    rng_live = random.Random(1739)
    live_kp = seasign_62bit_25alphabet_keygen(
        rng_live, secret=secrets["mixed"])
    assert live_kp is not None, "live keygen must succeed"
    live_sigs = []
    live_sign_times = []
    live_verify_times = []
    live_verify_ok = 0
    for i in range(2):
        message = f"seasign 62bit 25alphabet round 173 live mixed {i}"
        ts = time.time()
        sig = seasign_62bit_25alphabet_sign(live_kp, message, rng_live)
        live_sign_times.append(time.time() - ts)
        assert sig is not None, "live sign must succeed"
        tv = time.time()
        ok = seasign_62bit_25alphabet_verify(live_kp["public_curve"],
                                        message, sig)
        live_verify_times.append(time.time() - tv)
        assert ok, "live signature must verify"
        live_verify_ok += 1
        live_sigs.append(sig)
    t_live_sign = time.time()

    # Re-verify two staged signatures live (fresh group
    # action, staged curves only as inputs).
    staged_reverify = []
    for name in ("all_minus2", "mixed"):
        entry = sigs_stage["signatures"][name][0]
        sig = _sig_from_json(entry)
        pk_curve = tuple(
            sigs_stage["public_curves"][name])
        ok = seasign_62bit_25alphabet_verify(
            pk_curve,
            f"seasign 62bit 25alphabet round 173 {name} 0", sig)
        assert ok, f"staged signature {name} 0 must verify live"
        staged_reverify.append({"secret": name, "verified": ok})
    t_reverify = time.time()

    # --- Tamper tests, live, on the first staged
    # signature (all_minus2 0): modified message, modified
    # response (still inside [-66, 66]), modified challenge,
    # wrong public key. All four must be rejected.
    first_entry = sigs_stage["signatures"]["all_minus2"][0]
    first_sig = _sig_from_json(first_entry)
    first_pk = tuple(
        sigs_stage["public_curves"]["all_minus2"])
    message0 = "seasign 62bit 25alphabet round 173 all_minus2 0"
    tamper_message = seasign_62bit_25alphabet_verify(
        first_pk, message0 + " (forged)", first_sig)
    tampered = dict(first_sig)
    tampered["response"] = list(first_sig["response"])
    idx = next(i for i, v in enumerate(tampered["response"])
               if v < A_BOUND)
    tampered["response"][idx] += 1
    tamper_response = seasign_62bit_25alphabet_verify(
        first_pk, message0, tampered)
    tampered_ch = dict(first_sig)
    tampered_ch["challenge"] = list(first_sig["challenge"])
    v0 = tampered_ch["challenge"][0]
    tampered_ch["challenge"][0] = -12 if v0 == 12 else v0 + 1
    tamper_challenge = seasign_62bit_25alphabet_verify(
        first_pk, message0, tampered_ch)
    other = seasign_62bit_25alphabet_keygen(rng_live)
    assert other is not None, "tamper keygen must succeed"
    tamper_pubkey = seasign_62bit_25alphabet_verify(
        other["public_curve"], message0, first_sig)
    tamper_rejected = (not tamper_message
                       and not tamper_response
                       and not tamper_challenge
                       and not tamper_pubkey)
    assert tamper_rejected, "all four tamper tests must reject"
    # The staged tamper stage must agree with the live run.
    assert tamper_stage["tamper_rejected"] is True
    assert tamper_stage["tamper_message_rejected"] is True
    assert tamper_stage["tamper_response_rejected"] is True
    assert tamper_stage["tamper_challenge_rejected"] is True
    assert tamper_stage["tamper_pubkey_rejected"] is True
    t_tamper = time.time()

    # --- Assertions on the staged claims.
    before_stats = before["before_response_stats"]
    for name, sk in secrets.items():
        assert abs(before_stats[name]["mean"]
                   - before_stats[name]["expected_mean"]) < 0.05
        assert before["before_real"][name]["min"] >= \
            before["before_real"][name]["predicted_min"]
        assert before["before_real"][name]["max"] <= \
            before["before_real"][name]["predicted_max"]
    # Theoretical before-TV at 25-ary is 4/25 = 0.16, so the 0.13 bound keeps margin below it while still requiring the secrets to be far apart.
    assert tv_before > 0.13, "before: secrets far apart"
    mean_gap_before = round(
        before_stats["all_minus2"]["mean"]
        - before_stats["all_plus2"]["mean"], 4)
    assert abs(mean_gap_before - 4.0) < 0.1
    acceptance_rate = sigs_stage["acceptance_rate"]
    assert abs(acceptance_rate - EXPECTED_ACCEPTANCE) < 0.05
    assert sigs_stage["verify_ok"] == sigs_stage["total_signatures"]
    after_stats = sigs_stage["after_response_stats_real"]
    after_synth_stats = after_synth["after_response_stats_synthetic"]
    for name in secrets:
        # Real-mean bound 7.2: per-secret mean over 210 coordinates of uniform [-66, 66] has std ~2.65, so 7.2 is the same ~2.7 sigma margin Round 172 used for its 6.5 at 121 values.
        assert abs(after_stats[name]["mean"]) < 7.2
        assert abs(after_synth_stats[name]["mean"]) < 0.25
        # Synthetic chi2 bound 185: 133 bins (df 132), 99th percentile ~170, same margin class as Round 172.
        assert after_synth_stats[name]["chi2_vs_uniform"] < 185
    assert tv_after_synth < 0.05, \
        "after: secrets indistinguishable"
    mean_gap_after_synth = round(
        after_synth_stats["all_minus2"]["mean"]
        - after_synth_stats["all_plus2"]["mean"], 4)
    assert abs(mean_gap_after_synth) < 0.3
    mean_gap_after = round(
        after_stats["all_minus2"]["mean"]
        - after_stats["all_plus2"]["mean"], 4)

    challenge_vs_h_floor = round(CHALLENGE_SPACE / h_floor, 1)
    challenge_vs_h_max = round(CHALLENGE_SPACE / h_max, 1)
    response_vs_h_floor = round(
        (2 * A_BOUND + 1) ** CHALLENGE_POSITIONS / h_floor, 1)
    trade_off = (
        "Widening the challenge alphabet to 25-ary at the same "
        "prime grows the challenge space 3.2x over Round 172 "
        "(25^14 vs 23^14) while keeping acceptance usable: "
        f"measured acceptance is {acceptance_rate} (expected "
        f"{round(EXPECTED_ACCEPTANCE, 4)}, ~{round(1 / EXPECTED_ACCEPTANCE, 1)} "
        "trials per signature), "
        f"{round(acceptance_rate / OLD_EXPECTED_ACCEPTANCE, 2)}x "
        "the Round 172 expected rate 0.0655. The widening is "
        "validated against the EXACT acting-group order "
        f"3,614,993,613 from Round 163 (not an estimate): the "
        f"challenge space exceeds it by {challenge_vs_h_floor}x "
        "(was 3,206,876,018.5x at 23^14 against the true order), and the "
        f"response box exceeds it by {response_vs_h_floor}x. "
        "The synthetic total-variation distance between the "
        "two extreme secrets is "
        f"{tv_after_synth} (was {tv_before} before rejection "
        "sampling), so the leak stays closed: the uniformity "
        "argument depends only on R - A = 14, which holds at "
        "the new (R, A) = (80, 66). Verification is "
        "unaffected - 45/45 staged signatures verify, the "
        "live signatures verify, and all four tamper tests "
        "reject. The cost is a wider randomness support "
        "(161 values, vs 147 at R = 73 in Round 172) and a "
        "wider accepted response range (133 values, vs 121), "
        "while trials per signature stay about 14.5 (vs "
        "15.6 measured in Round 172); mean signing time per "
        "signature stays minutes-scale for the whole staged "
        "batch. "
        "The ideal-order check is what makes the alphabet "
        "widening safe: the smallest prime-ideal order is "
        "36,515,087 ([l_47] = h_floor / 99), far above the "
        "25-value challenge alphabet and the 133-value "
        "response range, and nine of the fourteen ideals "
        "have full order h_floor, so the fourteen ideals "
        "generate the class group.")
    return {
        "scheme": (
            "SeaSign-style Fiat-Shamir over the CSIDH "
            "class-group action with rejection sampling at "
            "the 62-bit prime, validated against the exact "
            "class-group data (SHA-256 challenge in "
            "{-12,-11,-10,-9,-8,-7,-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6,7,8,9,10,11,12}^14, response z = r + e - sk, "
            "verify [z]E_pk == [e]C) - Round 173 widens the "
            "challenge alphabet to 25-ary at R = 80, A = 66"),
        "prime": P,
        "prime_factorisation": (
            "p + 1 = 4*3*5*7*11*13*17*19*23*29*37*41*47*53*61"),
        "prime_search": {
            "pairs_tried": prime_search["pairs_tried"],
            "new_primes": prime_search["found"].get("new_primes"),
            "reused_prime": prime_search["found"]["p"],
            "reuse_reason": prime_search["found"]["reuse_reason"],
            "time_box_seconds": prime_search["time_box_seconds"],
            "search_seconds": prime_search["elapsed_seconds"],
            "search_reason": (
                "no new prime search: the 62-bit prime is "
                "reused, because the exact class-group data "
                "at this prime (Round 163) is what justifies "
                "the larger challenge space; a fresh prime "
                "would need its class number re-derived"),
        },
        "primality_bases": list(PRIMALITY_BASES),
        "primality_bases_extended": list(PRIMALITY_BASES_EXT),
        "primality_note": (
            "seven bases 2..17 are deterministic only for "
            "n < 3474749660383; this 62-bit prime exceeds "
            "that bound, so primality rests on the thirteen "
            "prime bases 2..41 (deterministic for "
            "n < 3317044064679887385961981)"),
        "primes": list(ELLS),
        "prime_bits": P.bit_length(),
        "base_curve": "y^2 = x^3 + x",
        "base_j": base_j,
        "class_number": {
            "acting_group_order_floor": h_floor,
            "acting_group_order_floor_factors": {
                str(k): v for k, v in H_FLOOR_FACTORS.items()},
            "max_order": h_max,
            "max_order_factors": {
                str(k): v for k, v in H_MAX_FACTORS.items()},
            "acting_group_structure": (
                "cyclic C3614993613 = C9 x C7 x C11 x C71 "
                "x C73471"),
            "max_order_structure": (
                "cyclic C1204997871 = C3 x C7 x C11 x C71 "
                "x C73471"),
            "conductor_ratio_ok": h_floor == 3 * h_max,
            "source": (
                "Round 163 staged results "
                "(csidh_class_number_62bit_staged.json), "
                "loaded and cross-checked here; NOT "
                "re-derived by enumeration"),
            "factorisations_checked_live": True,
        },
        "prime_ideal_orders": {
            "floor": {str(k): v for k, v in
                      IDEAL_ORDERS_FLOOR.items()},
            "max": {str(k): v for k, v in
                    IDEAL_ORDERS_MAX.items()},
            "min_order": min_ideal_order,
            "min_order_ideal": 47,
            "min_order_ratio_to_h_floor": "h_floor / 99",
            "deficient_ideals_floor": {
                "3": "h_floor / 3",
                "5": "h_floor / 3",
                "19": "h_floor / 7",
                "23": "h_floor / 9",
                "47": "h_floor / 99"},
            "deficient_ideals_max": {
                "3": "h_max / 3",
                "5": "h_max / 3",
                "19": "h_max / 7",
                "23": "h_max / 3",
                "47": "h_max / 33"},
            "full_order_count_floor": full_order_count,
            "generate_class_group": (
                "yes: nine ideals have full order "
                "h_floor, each generating the whole acting "
                "group on its own"),
            "live_rederivation": (
                "all fourteen floor and all fourteen max "
                "orders re-derived live by divisor search "
                "over the stored prime-ideal forms"),
            "ideal_order_seconds": round(t_ideals - t_class, 3),
        },
        "key_exchange_shared_j": jAB,
        "key_exchange_match": kex["key_exchange_match"],
        "key_exchange_seconds_staged": kex["elapsed_seconds"],
        "secret_bound": SK_BOUND,
        "randomness_bound": R_BOUND,
        "acceptance_bound": A_BOUND,
        "rejection_criterion": (
            "accept iff every coordinate of z = r + e - sk "
            "lies in [-66, 66]; R - A = 14 is the maximum "
            "possible |e_i - sk_i| with e_i in {-12..12} and "
            "sk_i in [-2, 2], so the accepted response is "
            "exactly uniform over [-66, 66]^14, independent "
            "of the secret key"),
        "challenge_space": CHALLENGE_SPACE,
        "challenge_space_description": "{-12,-11,-10,-9,-8,-7,-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6,7,8,9,10,11,12}^14 (25^14)",
        "challenge_space_bits": round(
            math.log2(CHALLENGE_SPACE), 2),
        "challenge_space_growth_vs_round_172": round(
            CHALLENGE_SPACE / OLD_CHALLENGE_SPACE, 1),
        "challenge_space_growth_vs_round_161": round(
            CHALLENGE_SPACE / 5 ** 14, 1),
        "challenge_space_vs_exact_acting_group_order":
            challenge_vs_h_floor,
        "challenge_space_vs_exact_max_order": challenge_vs_h_max,
        "challenge_space_vs_old_5ary_at_true_order": round(
            5 ** 14 / h_floor, 2),
        "response_box_vs_exact_acting_group_order":
            response_vs_h_floor,
        "challenge_base": CHALLENGE_BASE,
        "challenge_positions": CHALLENGE_POSITIONS,
        "expected_acceptance_rate": round(EXPECTED_ACCEPTANCE, 4),
        "expected_acceptance_formula": "(133/161)^14",
        "expected_trials_per_signature": round(
            1 / EXPECTED_ACCEPTANCE, 2),
        "signatures_per_secret": sigs_stage["signatures_per_secret"],
        "total_signatures": sigs_stage["total_signatures"],
        "total_trials": sigs_stage["total_trials"],
        "acceptance_rate": acceptance_rate,
        "acceptance_vs_round_172_expected": round(
            acceptance_rate / OLD_EXPECTED_ACCEPTANCE, 2),
        "mean_sign_seconds_staged": sigs_stage["mean_sign_seconds"],
        "max_sign_seconds_staged": sigs_stage["max_sign_seconds"],
        "mean_verify_seconds_staged":
            sigs_stage["mean_verify_seconds"],
        "max_verify_seconds_staged":
            sigs_stage["max_verify_seconds"],
        "verify_ok": sigs_stage["verify_ok"],
        "verify_all_ok": sigs_stage["verify_ok"]
            == sigs_stage["total_signatures"],
        "staged_signature_seconds": sigs_stage["elapsed_seconds"],
        "before_synthetic_samples_per_secret":
            before["n_before"],
        "before_response_stats": before_stats,
        "before_total_variation_minus2_vs_plus2": tv_before,
        "before_mean_gap_minus2_vs_plus2": mean_gap_before,
        "before_leak": (
            "response mean equals -sk (gap 4.0 between the "
            "two extreme secrets); supports shifted by the "
            "secret ([-12,16] for sk=-2 vs [-16,12] for sk=+2, "
            "overlapping on [-12,12]); "
            "P(z=16|sk=-2)=1/125, P(z=16|sk=+2)=0"),
        "before_real_signatures_per_secret":
            before["before_real_signatures_per_secret"],
        "before_real_response_stats": before["before_real"],
        "before_synthetic_seconds_staged": before["elapsed_seconds"],
        "after_response_stats_real": after_stats,
        "after_mean_gap_minus2_vs_plus2_real": mean_gap_after,
        "after_total_variation_minus2_vs_plus2": tv_after_real,
        "after_total_variation_real_note": (
            "real signatures only: 210 response coordinates "
            "per secret over 133 bins, so this TV is "
            "noise-dominated (expected ~0.45 for two "
            "identical uniform distributions at this n); "
            "the tight leak check is the synthetic TV "
            "below at 5000 accepted signatures per secret"),
        "after_synthetic_accepted_per_secret":
            after_synth["n_after"],
        "after_response_stats_synthetic": after_synth_stats,
        "after_total_variation_minus2_vs_plus2_synthetic":
            tv_after_synth,
        "after_mean_gap_minus2_vs_plus2_synthetic":
            mean_gap_after_synth,
        "after_leak_closed": (
            "accepted response uniform over [-66, 66]^14 for "
            "every secret: per-secret means ~0, ranges "
            "coincide at [-66, 66], chi-square consistent "
            "with uniform, synthetic total-variation "
            "distance between the two extreme secrets "
            f"{tv_after_synth} (was {tv_before}); the "
            f"real-signature TV is {tv_after_real}, "
            "consistent with sampling noise at n = 210"),
        "after_synthetic_seconds_staged":
            after_synth["elapsed_seconds"],
        "live_keygen_public_j": live_kp["public_j"],
        "live_signatures": len(live_sigs),
        "live_sign_trials": [s["trials"] for s in live_sigs],
        "live_sign_seconds": [round(t, 3)
                              for t in live_sign_times],
        "live_verify_ok": live_verify_ok,
        "live_verify_seconds": [round(t, 3)
                                for t in live_verify_times],
        "staged_signatures_reverified_live": staged_reverify,
        "tamper_message_rejected": not tamper_message,
        "tamper_response_rejected": not tamper_response,
        "tamper_challenge_rejected": not tamper_challenge,
        "tamper_pubkey_rejected": not tamper_pubkey,
        "tamper_rejected": tamper_rejected,
        "tamper_response_index": idx,
        "tamper_staged_agrees_with_live": True,
        "tamper_seconds_staged": tamper_stage["elapsed_seconds"],
        "trade_off": trade_off,
        "setup_seconds": round(t_setup - t0, 3),
        "class_number_load_seconds": round(t_class - t_setup, 3),
        "ideal_order_live_seconds": round(t_ideals - t_class, 3),
        "load_staged_seconds": round(t_load - t_ideals, 3),
        "recheck_staged_seconds": round(t_recheck - t_load, 3),
        "live_sign_seconds_total": round(t_live_sign - t_recheck, 3),
        "live_reverify_seconds": round(t_reverify - t_live_sign, 3),
        "live_tamper_seconds": round(t_tamper - t_reverify, 3),
        "total_seconds": round(time.time() - t0, 1),
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "csidh_seasign_62bit_25alphabet_" + n) for n in
            ("prime_search.json", "stage1_kex.json",
             "stage2_before.json", "stage3_signatures.json",
             "stage4_after_synth.json", "stage5_tamper.json")],
        "remaining_toy_simplifications": (
            "challenge space only 25^14 = 37252902984619140625 (~65.0 "
            "bits), still toy next to production SeaSign's "
            "~128 bits; small secret / randomness bounds; "
            "class number and ideal orders loaded from the "
            "Round 163 shipped results and re-checked live "
            "by divisor search, not independently derived "
            "by enumeration here; commitment distribution "
            "uniform only up to the SeaSign heuristic "
            "(accepted r uniform over a secret-shifted box "
            "of 133^14 values) - exact uniformity is proven "
            "here only for the response; widening the "
            "alphabet to 25-ary at fixed R = 73, A = 59 would "
            "give acceptance only (119/147)^14 ~= 0.0519, and "
            "at R = 76, A = 62 it would keep the response "
            "box at 125 values with acceptance (125/153)^14 "
            "~= 0.0590, so R = 80, A = 66 is what gives the "
            "best acceptance at this alphabet; "
            "the next alphabet step, 27-ary at "
            "(R, A) = (87, 72), is the natural Round 174 "
            "experiment"),
    }


def demo() -> dict:
    """Short alias for the staged demo: loads the shipped
    staged JSONs plus the Round 163 class-number JSON and
    runs a small live set (one fresh keygen, two fresh
    signatures with sign/verify, re-verification of two
    staged signatures, four tamper tests live)."""
    return csidh_seasign_62bit_25alphabet_demo()


if __name__ == "__main__":
    # Running the file directly (python3 <module>.py) needs
    # the repo root on sys.path for the live ideal-order
    # re-derivation import inside the demo.
    _repo_root = os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))))
    if _repo_root not in sys.path:
        sys.path.insert(0, _repo_root)
    _result = demo()
    print("SeaSign 62-bit 25-alphabet demo (Round 173):")
    print(f"  challenge space: {_result['challenge_space']} "
          f"({_result['challenge_space_bits']} bits)")
    print(f"  expected acceptance: "
          f"{_result['expected_acceptance_rate']}, measured: "
          f"{_result['acceptance_rate']} over "
          f"{_result['total_trials']} trials")
    print(f"  verify: {_result['verify_ok']}/"
          f"{_result['total_signatures']} staged, "
          f"{_result['live_verify_ok']} live")
    print(f"  shared j: {_result['key_exchange_shared_j']}")
    print(f"  leak TV before: "
          f"{_result['before_total_variation_minus2_vs_plus2']}, "
          f"synthetic after: "
          f"{_result['after_total_variation_minus2_vs_plus2_synthetic']}")
    print(f"  tamper rejected: {_result['tamper_rejected']}")
    print(f"  total seconds: {_result['total_seconds']}")
