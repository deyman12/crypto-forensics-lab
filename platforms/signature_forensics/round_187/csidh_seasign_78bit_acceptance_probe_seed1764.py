"""SeaSign acceptance probe, second fresh secret at the 78-bit prime
(Round 187).

Background. At the 78-bit prime (p = 154975701731876023378379)
the 37-ary reading in Round 185 ran ABOVE expected: 0.0962
measured vs 0.0825 expected over 45 signatures / 468 trials
with the fixed (non-fresh) secrets (all-minus-2, all-plus-2,
mixed), about 1.08 sigma above the binomial std at n = 468.
It is the eleventh acceptance reading at the 78-bit prime,
and the series now stands above, below, below, below, above,
above, above, above, above, below, above, with still no
consistent directional pattern. The 19-ary fresh-secret
series is CLOSED and is not extended here: two fresh secrets
read normal (seed 1754 z = +0.19, seed 1755 z = +0.08),
pooled old-plus-1754-plus-1755 78-bit z = 0.04, p = 0.9656
(180 successes over 3211 trials), so the 19-ary mixed
pattern does not follow fresh keys. The 23-ary fresh-secret
probe (seed 1756, Round 179) also read normal: 0.0749 over
601 trials, single-reading z = +0.92, 45/45 verify, and the
pooled 23-ary test fell back inside 2 sigma (z = -1.55,
p = 0.1207), so the low Round 178 23-ary reading does not
follow fresh keys either. The 25-ary fresh-secret probe
(seed 1757, Round 180) also read normal: 0.0602 over 747
trials, single-reading z = -0.94, 45/45 verify, and the
pooled 25-ary test fell back inside 2 sigma (z = -0.40,
p = 0.6893), so the above-expected Round 179 25-ary reading
does not follow fresh keys either. The 27-ary fresh-secret
probe (seed 1758, Round 181) also read normal: 0.0777 over
579 trials, single-reading z = +0.54, 45/45 verify,
None-commitments 0, and the pooled 27-ary test fell back
inside 2 sigma (z = +0.88, p = 0.3786), so the
above-expected Round 180 27-ary reading does not follow
fresh keys either. The 29-ary fresh-secret probe (seed 1759,
Round 182) also read normal: 0.0713 over 631 trials,
single-reading z = -0.30, 45/45 verify, None-commitments 0,
and the pooled 29-ary test fell back inside 2 sigma
(z = +0.19, p = 0.8488), so the above-expected Round 181
29-ary reading does not follow fresh keys either. The
31-ary fresh-secret probe (seed 1760, Round 183) also read
normal: 0.0801 over 562 trials, single-reading z = +0.29,
45/45 verify, None-commitments 0, and the pooled 31-ary
test fell back inside 2 sigma (z = +0.69, p = 0.4929), so
the above-expected Round 182 31-ary reading does not
follow fresh keys either. The 33-ary fresh-secret probe
(seed 1761, Round 184) also read normal: 0.0713 over 631
trials, single-reading z = -0.71, 45/45 verify,
None-commitments 0, and the pooled 33-ary test fell back
inside 2 sigma (z = -0.07, p = 0.943), so the
above-expected Round 183 33-ary reading does not follow
fresh keys either. The 35-ary fresh-secret probe
(seed 1762, Round 185) also read normal: 0.0856 over 526
trials, single-reading z = +0.40, 45/45 verify,
None-commitments 0, and the pooled 35-ary test fell back
inside 2 sigma (z = -0.08, p = 0.9388), so the
below-expected Round 184 35-ary reading does not follow
fresh keys either. The first 37-ary fresh-secret probe
(seed 1763, Round 186) did NOT read normal: 0.0980 over
459 trials, single-reading z = +1.21, 45/45 verify,
None-commitments 0, and the pooled 37-ary test over Round
185 plus 1763 stayed above expected (90 successes over 927
trials, z = +1.62, p = 0.1054), so the above-expected Round
185 reading does not follow fresh keys in the usual sense:
two above-expected readings in a row, one fixed and one
fresh, point at the prime or the parameters rather than the
old keys. This module is the second 37-ary fresh-secret
probe: one more fresh secret (seed 1764), 45 signatures at
the same 37-ary parameters as Round 185 and Round 186. If
it also reads above expected, that is three above-expected
37-ary readings in a row, and the pooled three-reading test
is the verdict: the question stays open and points at the
prime or the parameters, and no third fresh 37-ary secret
is run. If it reads normal, the pooled three-reading test
decides whether the earlier two readings were fluctuation
or a real excess.

Tests, all at the 37-ary parameters (R, A) = (122, 102),
expected acceptance (205/245)^14 = 0.08246 (recomputed from
the formula in this module, not copied from any brief):
1. Fresh secret at the 78-bit prime: a new secret key pair
   from seed 1764, 45 signatures, acceptance measured.
2. Rejection decomposition: for rejected commitments, which
   digit positions caused the rejection, per-position
   rejection rates, and the distribution of the challenge
   digits vs uniform. Rejections should be uniform across
   the 14 positions and challenge digits uniform over the 37
   values; concentration would point at a mechanism. The
   digit range is verified explicitly: min -18, max 18, and
   digits -18 and 18 must both appear.
3. Pooled significance: the Round 185 37-ary reading (45
   successes over 468 trials), the Round 186 seed 1763
   reading (45 successes over 459 trials), and this new
   seed 1764 reading combined into one pooled three-reading
   test, with the pooled gap, its z-score, and an updated
   verdict. The Round 185 reading alone and the pooled
   Round 185 plus 1763 test are reported alongside.

The isogeny machinery is the prime-parameterized copy of the
Round 186 probe helpers at the 78-bit prime, with the
CORRECTED challenge-hash offset -18, so the digits are
exactly {-18..18}. The Round 174 76-bit module mapped the
challenge hash with offset -12 for a 27-ary challenge,
giving digits in {-12..14}, not the intended {-13..13}:
its staged signatures contain the digit 14 twenty-two
times and never -13. No hash-mapping line is copied from
that module; the mapping here is written fresh for the
37-ary alphabet, where offset -18 is the correct one. The
signing and verification logic, the challenge hash (SHA-256
over "commitment_j|message"), and the rejection rule
(accept iff every coordinate of z = r + e - sk lies in
[-102, 102]) are otherwise unchanged. The staged driver lives
in the Round 187 stage directory (NOT /tmp, which VM
restarts clear); each signing stage checkpoints after each
signature so a restart resumes from the last completed
signature, with a per-signature RNG derived from the stage
seed so resumed runs reproduce the same signatures. The
demo loads the shipped staged artifacts and runs a small
live set (re-verification of one staged signature, one live
tamper check) in tens of seconds.

Class data: the exact class-group data for this prime was
established in Round 174 and is loaded from the shipped
Round 174 staged JSON (repo-local) and cross-checked live
here: acting group 940,996,953,375 cyclic, max order
313,665,651,125, conductor ratio 3x holds, smallest ideal
order [l_11] = 12,546,626,045 = h_max/25. The Round 174
key-exchange shared j = 75178235208152955901493 and the
17-alphabet stage-1 key-exchange shared j =
52390610343570529733709 are also asserted live against
their shipped staged JSONs; both contain the digit run
1782 and must survive any rename transform unchanged.

Expected acceptances used in this module are all recomputed
from the formula expected = ((2A + 1) / (2R + 1))^14, and
cross-checked against the previous rounds' staged modules:
37-ary at (122, 102) gives (205/245)^14 = 0.08246; 35-ary
at (115, 96) gives (193/231)^14 = 0.08077; 33-ary at
(108, 90) gives (181/217)^14 = 0.07890; 31-ary at
(101, 84) gives (169/203)^14 = 0.07682; 29-ary at (94, 78)
gives (157/189)^14 = 0.07450; 25-ary at (80, 66) gives
(133/161)^14 = 0.06892; 23-ary at (73, 60) gives
(121/147)^14 = 0.06555; 19-ary at (59, 48) gives
(97/119)^14 = 0.05717. BRIEF CORRECTION, carried from
Round 183: the Round 183 brief stated (181/217)^14 =
0.07898475, but the true value is 0.07889760, so 0.0789 is
correct and the brief value is off by about 0.000087; the
Round 183 B1 worker caught it by recomputing from the
formula, and this module uses the recomputed 0.0789 and
discloses the correction here; the wrong value appears
nowhere as a value. The 37-ary value (205/245)^14 =
0.08246 was recomputed in this module and cross-checked
against the Round 185 37-ary module, which states the same
value; no correction applies to it. BRIEF CORRECTION,
carried from Round 185: the Round 185 brief stated
(205/245)^14 as about 0.0823, but the true value is
0.08245725, so 0.0825 is correct and the brief value is low
by about 0.00016; the wrong value appears nowhere as a
value.

Remaining toy simplifications, disclosed. The challenge
space is 37^14 (~72.9 bits), still toy next to production
SeaSign. The class numbers and ideal orders are NOT
re-derived here; this probe reuses the prime whose exact
class-group data was established in Round 174 and checks
only primality, the p + 1 factorisation, and the shipped
class data live. Acceptance is proven secret-independent by
the rejection-sampling argument (R - A = 20 is the maximum
possible |e_i - sk_i|), so any key-specific reading would
itself need a mechanism outside that argument, such as a
commitment-side effect; the decomposition test is designed
to look for one. Two fresh secrets cannot prove a key
effect is absent in general; they can only show whether
these fresh keys read above expected or normal, which is
the discriminating observation the task asks for.
"""



import hashlib
import json
import math
import os
import random
import sys
import time
from pathlib import Path

P78 = 154975701731876023378379
ELLS = [3, 5, 7, 11, 13, 17, 19, 23, 29, 37, 41, 47, 53, 61]
TWIST_D = 2
E0 = (0, 1, 0)

SK_BOUND = 2
R_BOUND = 122
A_BOUND = 102
CHALLENGE_BASE = 37
CHALLENGE_POSITIONS = len(ELLS)
CHALLENGE_SPACE = CHALLENGE_BASE ** CHALLENGE_POSITIONS


def _expected_acceptance(r_bound, a_bound):
    """Expected SeaSign acceptance from the formula, with
    the challenge alphabet fixed at 37-ary and 14 positions:
    ((2A + 1) / (2R + 1))^14. Every expected value in this
    module is computed through this function."""
    return ((2 * a_bound + 1) / (2 * r_bound + 1)) \
        ** CHALLENGE_POSITIONS


EXPECTED_ACCEPTANCE = _expected_acceptance(R_BOUND, A_BOUND)

# Miller-Rabin bases. The twelve prime bases 2..37 are
# deterministic below 318665857834031151167461
# (Sorenson-Webster); this prime is inside that
# bound, so primality rests on them. The seven-base
# pattern of Rounds 158/159 is deterministic only for
# n < 3474749660383 and is not used as the claim here.
BASES_12 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
BASES_13 = BASES_12 + [41]
MR12_BOUND = 318665857834031151167461
PRIMALITY_BASES = BASES_12
PRIMALITY_BASES_7 = [2, 3, 5, 7, 11, 13, 17]
PRIMALITY_BASES_EXT = BASES_13

# Fresh secret, first draw of random.Random(seed) sampling
# in [-2, 2]^14. It differs from the three old signing
# secrets (all-minus-2, all-plus-2, mixed), from the old
# key exchange secret at this prime, and from the ten
# earlier fresh secrets (seed 1754, Round 177; seed 1755,
# Round 178; seed 1756, Round 179; seed 1757, Round 180;
# seed 1758, Round 181; seed 1759, Round 182; seed 1760,
# Round 183; seed 1761, Round 184; seed 1762, Round 185;
# seed 1763, Round 186).
FRESH_SEED_78 = 1764
SEED = 1764
# Fresh secrets by seed, INT keys (a flagship test looks
# secrets up by integer seed, never by a string key).
FRESH_SECRETS_BY_SEED = {
    1754: [-1, -1, 1, 1, -2, 0, 2, 1, 0, 2, 2, 1, -2, -1],
    1755: [0, 1, 1, -2, -1, -1, 0, -1, -2, 1, -2, -1, -2, -2],
    1756: [0, 1, 0, 1, 2, 1, 2, 1, 1, 0, 2, 1, 2, -1],
    1757: [2, 1, 1, -2, 0, -1, 2, -2, 2, 2, 1, -1, -1, 1],
    1758: [-1, 0, 1, 2, 2, 2, 1, 1, 2, 0, -2, 1, -1, 2],
    1759: [1, -1, 2, 2, 1, -2, -2, 2, 2, 0, -1, 0, 1, 0],
    1760: [2, 2, -1, -2, 1, -1, 2, -1, 1, -2, 1, 1, 1, 0],
    1761: [-2, 1, 2, 0, 2, -2, 0, -2, 0, 2, 2, -1, 1, -1],
    1762: [0, 2, -1, -1, -2, -2, -2, 0, -2, 1, 0, -1, 1, -1],
    1763: [2, 0, 0, -1, -1, 1, -1, 2, -1, -2, -1, 1, -1, 1],
    1764: [-1, -2, 0, 1, 1, -1, -1, 0, -1, -2, 2, -1, 2, 2],
}
FRESH_SECRET_78 = [-1, -2, 0, 1, 1, -1, -1, 0, -1, -2, 2, -1, 2, 2]
FRESH_SECRET_1761 = [-2, 1, 2, 0, 2, -2, 0, -2, 0, 2, 2, -1, 1, -1]
FRESH_SECRET_1762 = [0, 2, -1, -1, -2, -2, -2, 0, -2, 1, 0, -1, 1, -1]
FRESH_SECRET_1763 = [2, 0, 0, -1, -1, 1, -1, 2, -1, -2, -1, 1, -1, 1]
FRESH_SECRET_1760 = [2, 2, -1, -2, 1, -1, 2, -1, 1, -2, 1, 1, 1, 0]
FRESH_SECRET_1759 = [1, -1, 2, 2, 1, -2, -2, 2, 2, 0, -1, 0, 1, 0]
FRESH_SECRET_1758 = [-1, 0, 1, 2, 2, 2, 1, 1, 2, 0, -2, 1, -1, 2]
FRESH_SECRET_1757 = [2, 1, 1, -2, 0, -1, 2, -2, 2, 2, 1, -1, -1, 1]
FRESH_SECRET_1754 = [-1, -1, 1, 1, -2, 0, 2, 1, 0, 2, 2, 1, -2, -1]
FRESH_SECRET_1755 = [0, 1, 1, -2, -1, -1, 0, -1, -2, 1, -2, -1, -2, -2]
FRESH_SECRET_1756 = [0, 1, 0, 1, 2, 1, 2, 1, 1, 0, 2, 1, 2, -1]
OLD_SECRETS = {
    "all_minus2": [-2] * 14,
    "all_plus2": [2] * 14,
    "mixed": [2, -2, 1, -1, 0, 2, -2, 1, 0, -1, 2, -1, 2, -1],
}
OLD_KEX_ALICE_78 = [1, 0, -2, 1, 2, -1, 0, 1, -1, 2, 0, -2, 1, 2]
# Round 185 37-ary reading at the 78-bit prime, recomputed
# from the shipped staged stage-3 JSON, not copied from any
# brief: 45 signatures over 468 trials with the fixed
# (non-fresh) secrets, acceptance 0.0962 vs expected 0.0825,
# about 1.08 sigma above the binomial std at n = 468.
ROUND185_37ARY_TRIALS = 468
ROUND185_37ARY_SUCCESSES = 45
ROUND185_37ARY_READING_78 = (37, 122, 102, 468, 45)

# Round 186 37-ary reading at the 78-bit prime, recomputed
# from the shipped staged stage-1 JSON, not copied from any
# brief: 45 signatures over 459 trials with the first fresh
# secret (seed 1763), acceptance 0.0980 vs expected 0.0825,
# about 1.21 sigma above the binomial std at n = 459.
ROUND186_37ARY_TRIALS = 459
ROUND186_37ARY_SUCCESSES = 45
ROUND186_37ARY_READING_78 = (37, 122, 102, 459, 45)

# Round 174 key-exchange constants, cross-checked live in
# the demo against their shipped staged JSONs (NOT
# recomputed here). Both contain the digit run 1782 and
# must survive any rename transform unchanged: the Round
# 174 key exchange at this prime shared
# j = 75178235208152955901493, and the 17-alphabet stage-1
# key exchange shared j = 52390610343570529733709.
KEX_SHARED_J_ROUND174 = 75178235208152955901493
KEX_SHARED_J_17ALPHABET = 52390610343570529733709

# The Round 185 37-ary reading at this prime: (alphabet,
# R, A, trials, successes). The expected acceptance for the
# row is recomputed from the formula, never copied.
ROUND185_READING_78 = [ROUND185_37ARY_READING_78]

# The 19-ary fresh-secret series is CLOSED (seeds 1754 and
# 1755 both read normal, pooled 78-bit z = 0.04, p = 0.9656
# over 3211 trials) and is not extended by this module; the
# two readings are recorded here only as context, with their
# expected acceptances recomputed from the formula.
# 19-ary at (59, 48): seed 1754, 45 signatures over 766
# trials, acceptance 0.0587; seed 1755, 45 signatures over
# 778 trials, acceptance 0.0578.
SEED1754_19ARY_TRIALS = 766
SEED1755_19ARY_TRIALS = 778

# Sanity: the acceptance window must satisfy R - A = 20,
# the maximum possible |e_i - sk_i| with e_i in {-18..18}
# and sk_i in [-2, 2]; otherwise the accepted response
# would not be exactly uniform and secret-independent.
assert R_BOUND - A_BOUND == 20
assert CHALLENGE_BASE // 2 == 18
assert P78 + 1 == 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 \
    * 37 * 41 * 47 * 53 * 61 * 223 * 233
assert P78.bit_length() == 78


def _add(Pt, Qt, c, p):
    a2, a4, _a6 = c
    if Pt is None:
        return Qt
    if Qt is None:
        return Pt
    x1, y1 = Pt
    x2, y2 = Qt
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if Pt == Qt:
        lam = ((3 * x1 * x1 + 2 * a2 * x1 + a4)
               * pow(2 * y1, -1, p)) % p
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (lam * lam - a2 - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def _mul(k, Pt, c, p):
    R = None
    while k:
        if k & 1:
            R = _add(R, Pt, c, p)
        Pt = _add(Pt, Pt, c, p)
        k >>= 1
    return R


def _find_point(c, rng, p):
    a2, a4, a6 = c
    while True:
        x = rng.randrange(p)
        rhs = (x ** 3 + a2 * x * x + a4 * x + a6) % p
        if rhs != 0 and pow(rhs, (p - 1) // 2, p) == 1:
            return (x, pow(rhs, (p + 1) // 4, p))


def _j_invariant(c, p):
    a2, a4, a6 = c
    inv3 = pow(3, -1, p)
    ap = (a4 - a2 * a2 * inv3) % p
    bp = (a6 - a2 * a4 * inv3
          + 2 * a2 ** 3 * pow(27, -1, p)) % p
    den = (4 * ap ** 3 + 27 * bp * bp) % p
    if den == 0:
        return None
    return (1728 * 4 * ap ** 3 * pow(den, -1, p)) % p


def _solve3(rows, p):
    M = [r[:] for r in rows]
    n = 3
    for col in range(n):
        piv = next((r for r in range(col, n)
                    if M[r][col] % p != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, p)
        M[col] = [(v * inv) % p for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] % p != 0:
                f = M[r][col]
                M[r] = [(M[r][k] - f * M[col][k]) % p
                        for k in range(n + 1)]
    return [M[i][n] for i in range(n)]


def _isogeny(c, Pt, ell, rng, p):
    import itertools
    G = [None]
    Q = Pt
    for _ in range(ell - 1):
        G.append(Q)
        Q = _add(Q, Pt, c, p)

    def phi(R):
        xs = 0
        ys = 0
        for S in G:
            T = _add(R, S, c, p)
            if T is None:
                return None
            xs = (xs + T[0]) % p
            ys = (ys + T[1]) % p
        return (xs, ys)

    imgs = []
    tries = 0
    while len(imgs) < 3 and tries < 50:
        R = _find_point(c, rng, p)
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
            rows.append([X * X % p, X, 1,
                         (Y * Y - X ** 3) % p])
        sol = _solve3(rows, p)
        if sol is None:
            continue
        A2, A4, A6 = sol
        if not all((Y * Y - (X ** 3 + A2 * X * X + A4 * X + A6))
                   % p == 0 for X, Y in imgs):
            continue
        good = True
        for _ in range(3):
            R = _find_point(c, rng, p)
            T = phi(R)
            if T is None:
                continue
            X, Y = T
            if (Y * Y - (X ** 3 + A2 * X * X + A4 * X + A6)) % p:
                good = False
                break
        if good:
            return (A2, A4, A6)
    return None


def _torsion_point(c, ell, rng, p):
    for _ in range(20):
        R = _find_point(c, rng, p)
        Q = _mul((p + 1) // ell, R, c, p)
        if Q is not None and _mul(ell, Q, c, p) is None:
            return Q
    return None


def _twist(c, d, p):
    a2, a4, a6 = c
    return ((d * a2) % p, (d * d * a4) % p,
            (d ** 3 * a6) % p)


def _apply_ell(c, ell, direction, rng, p):
    if direction > 0:
        Q = _torsion_point(c, ell, rng, p)
        if Q is None:
            return None
        return _isogeny(c, Q, ell, rng, p)
    ct = _twist(c, TWIST_D, p)
    Q = _torsion_point(ct, ell, rng, p)
    if Q is None:
        return None
    c2 = _isogeny(ct, Q, ell, rng, p)
    if c2 is None:
        return None
    return _twist(c2, pow(TWIST_D, -1, p), p)


def _apply_key(c, exps, rng, p):
    cur = c
    for ell, e in zip(ELLS, exps):
        for _ in range(abs(e)):
            cur = _apply_ell(cur, ell, 1 if e > 0 else -1, rng, p)
            if cur is None:
                return None
    return cur


def _is_prime_mr(n, bases):
    """Deterministic Miller-Rabin over the given bases.
    Stdlib-only: no sympy dependency."""
    if n < 2:
        return False
    for small in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        if n % small == 0:
            return n == small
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
    """Primality for this module: the twelve prime bases 2..37
    carry the claim (deterministic below
    318665857834031151167461, Sorenson-Webster); the thirteen-
    base set 2..41 is a cross-check."""
    return _is_prime_mr(n, BASES_12)


def _challenge(commitment_j, message):
    """Base-37 challenge: SHA-256 -> integer mod 37^14 ->
    14 base-37 digits mapped to {-18, -17, -16, -15, -14, -13, -12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18}."""
    digest = hashlib.sha256(
        f"{commitment_j}|{message}".encode()).digest()
    n = int.from_bytes(digest, "big") % CHALLENGE_SPACE
    e = []
    for _ in range(CHALLENGE_POSITIONS):
        e.append((n % CHALLENGE_BASE) - 18)
        n //= CHALLENGE_BASE
    if all(v == 0 for v in e):
        e[0] = 1
    return e


def _sample_vector(rng, bound):
    while True:
        v = [rng.randint(-bound, bound) for _ in ELLS]
        if any(x != 0 for x in v):
            return v


# ----------------------------------------------------------------
# SeaSign-style signatures with rejection sampling at the
# 37-ary challenge space, R = 122, A = 102, at either prime.
#
# Secret key: exponent vector sk in [-SK_BOUND, SK_BOUND]^14.
# Public key: the curve E_pk = [sk]E0 (reported as its
# j-invariant; the curve itself is kept for verification).
# Sign(m): repeat sampling r in [-R_BOUND, R_BOUND]^14 and
#   commitment C = [r]E0, challenge e = H(j(C) || m),
#   response z = r + e - sk, until every coordinate of z
#   lies in [-A_BOUND, A_BOUND]. The trace variant records
#   every trial (accepted and rejected): the randomness r,
#   the challenge e, and the list of positions where z fell
#   outside [-A_BOUND, A_BOUND]. A None commitment (the
#   group action failed) is recorded separately and does
#   not count as a rejection trial, matching the Round 173
#   control probe convention.
# Verify(pk, m, sig): recompute e from j(C) and m, then
#   check [z]E_pk == [e]C (equal j-invariants). Correct
#   because [z]E_pk = [z + sk]E0 = [r + e]E0 = [e]C.
# ----------------------------------------------------------------


def probe_keygen(rng, p, secret=None):
    sk = list(secret) if secret is not None \
        else _sample_vector(rng, SK_BOUND)
    pk_curve = _apply_key(E0, sk, rng, p)
    if pk_curve is None:
        return None
    return {"secret": sk, "public_curve": pk_curve,
            "public_j": _j_invariant(pk_curve, p)}


def probe_sign_traced(keypair, message, rng, p, max_trials=2000):
    """Sign with rejection sampling at (R, A) = (122, 102),
    recording the full trial trace. Returns (sig, trace)
    where trace holds every trial; None if no trial was
    accepted within max_trials."""
    sk = keypair["secret"]
    trace = {"trials": [], "none_commitments": 0}
    for trial in range(1, max_trials + 1):
        r = _sample_vector(rng, R_BOUND)
        commitment = _apply_key(E0, r, rng, p)
        if commitment is None:
            trace["none_commitments"] += 1
            continue
        commitment_j = _j_invariant(commitment, p)
        e = _challenge(commitment_j, message)
        z = [r[i] + e[i] - sk[i] for i in range(len(ELLS))]
        failed = [i for i, v in enumerate(z)
                  if v < -A_BOUND or v > A_BOUND]
        trace["trials"].append(
            {"r": r, "e": e, "failed_positions": failed})
        if not failed:
            sig = {"commitment_curve": commitment,
                   "commitment_j": commitment_j,
                   "challenge": e, "response": z,
                   "trials": trial}
            return sig, trace
    return None, trace


def probe_verify(public_curve, message, sig, p):
    e = _challenge(sig["commitment_j"], message)
    if e != sig["challenge"]:
        return False
    lhs = _apply_key(public_curve, sig["response"],
                     random.Random(0), p)
    if lhs is None:
        return False
    rhs = _apply_key(sig["commitment_curve"], e,
                     random.Random(0), p)
    if rhs is None:
        return False
    return _j_invariant(lhs, p) == _j_invariant(rhs, p)


def _sig_from_json(d):
    """Rebuild a signature dict from its staged JSON form
    (curves stored as lists)."""
    return {"commitment_curve": tuple(d["commitment_curve"]),
            "commitment_j": d["commitment_j"],
            "challenge": list(d["challenge"]),
            "response": list(d["response"]),
            "trials": d["trials"]}


def _pooled_test(readings):
    """Pooled binomial test over readings, each a tuple
    (trials, successes, expected_probability). Returns the
    pooled successes, trials, expected successes, variance,
    z-score, and two-sided p-value (normal approximation
    via math.erfc). The normal approximation is sound here:
    every pooled set has hundreds of trials and expected
    successes well above 30."""
    total_trials = sum(n for n, _k, _p in readings)
    total_success = sum(k for _n, k, _p in readings)
    mu = sum(n * p for n, _k, p in readings)
    var = sum(n * p * (1.0 - p) for n, _k, p in readings)
    sd = math.sqrt(var)
    z = (total_success - mu) / sd if sd > 0 else 0.0
    p_two = math.erfc(abs(z) / math.sqrt(2.0))
    return {
        "trials": total_trials,
        "successes": total_success,
        "expected_successes": round(mu, 2),
        "observed_rate": round(total_success / total_trials, 4)
        if total_trials else 0.0,
        "expected_rate": round(mu / total_trials, 4)
        if total_trials else 0.0,
        "gap_successes": round(total_success - mu, 2),
        "variance": round(var, 2),
        "sd": round(sd, 2),
        "z": round(z, 2),
        "p_two_sided": round(p_two, 4),
    }


def _decompose_trace(trace, label):
    """Rejection decomposition for one staged signing run.
    Per-position rejection counts and rates over rejected
    trials, the mean failed-position count per rejected
    trial, a chi-square of the per-position counts against
    uniform across the 14 positions, and the challenge
    digit histogram over all trials vs uniform over the 37
    values (chi-square pooled over positions). Expected
    values under the null: per-coordinate acceptance is
    (2A + 1) / (2R + 1) = 205/245, so the per-coordinate
    failure probability is 40/245 = 0.16327, the expected
    failed count per rejected trial is
    14 * (40/245) / (1 - 0.08246) = 2.49, the expected per-position
    rejection count is 1/14 of the total failed count, and the
    expected per-position rejection rate is that count divided
    by the number of rejected trials."""
    trials = trace["trials"]
    n_trials = len(trials)
    rejected = [t for t in trials if t["failed_positions"]]
    n_rejected = len(rejected)
    per_position_counts = [0] * CHALLENGE_POSITIONS
    total_failed = 0
    for t in rejected:
        total_failed += len(t["failed_positions"])
        for i in t["failed_positions"]:
            per_position_counts[i] += 1
    per_position_rates = [
        round(c / n_rejected, 4) if n_rejected else 0.0
        for c in per_position_counts]
    expected_per_position = total_failed / CHALLENGE_POSITIONS \
        if total_failed else 0.0
    if total_failed:
        chi2_positions = sum(
            (c - expected_per_position) ** 2 / expected_per_position
            for c in per_position_counts)
    else:
        chi2_positions = 0.0
    digit_counts = [0] * CHALLENGE_BASE
    digit_min = None
    digit_max = None
    for t in trials:
        for v in t["e"]:
            digit_counts[v + 18] += 1
            digit_min = v if digit_min is None else min(digit_min, v)
            digit_max = v if digit_max is None else max(digit_max, v)
    n_digits = n_trials * CHALLENGE_POSITIONS
    expected_digit = n_digits / CHALLENGE_BASE if n_digits else 0.0
    if expected_digit > 0:
        chi2_digits = sum(
            (c - expected_digit) ** 2 / expected_digit
            for c in digit_counts)
    else:
        chi2_digits = 0.0
    per_coord_fail = 1.0 - (2 * A_BOUND + 1) / (2 * R_BOUND + 1)
    expected_failed_per_rejected = round(
        CHALLENGE_POSITIONS * per_coord_fail
        / (1.0 - EXPECTED_ACCEPTANCE), 2)
    return {
        "label": label,
        "trials": n_trials,
        "rejected_trials": n_rejected,
        "none_commitments": trace.get("none_commitments", 0),
        "per_position_rejection_counts": per_position_counts,
        "per_position_rejection_rates": per_position_rates,
        "per_position_rejection_min": min(per_position_rates)
        if per_position_rates else 0.0,
        "per_position_rejection_max": max(per_position_rates)
        if per_position_rates else 0.0,
        "total_failed_positions": total_failed,
        "mean_failed_per_rejected_trial": round(
            total_failed / n_rejected, 2) if n_rejected else 0.0,
        "expected_failed_per_rejected_trial":
            expected_failed_per_rejected,
        "expected_per_position_rate": round(
            (total_failed / n_rejected) / CHALLENGE_POSITIONS, 4)
        if n_rejected else 0.0,
        "chi2_positions_vs_uniform_df13": round(chi2_positions, 2),
        "challenge_digit_counts": digit_counts,
        "challenge_digit_min": digit_min,
        "challenge_digit_max": digit_max,
        "challenge_digit_chi2_vs_uniform": round(chi2_digits, 2),
        "challenge_digit_chi2_df": 36,
    }


def _load_stage(name):
    path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "csidh_seasign_78bit_acceptance_probe_seed1764_" + name)
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"staged artifact missing: {path} - run the staged "
            "driver first")
    with open(path) as f:
        return json.load(f)


def _load_class_data():
    path = (Path(__file__).resolve().parent.parent / "round_174"
            / "csidh_prime_78bit_class_number_staged.json")
    if not path.exists():
        raise FileNotFoundError(
            f"class data missing: {path} - Round 174 shipped JSON")
    with open(path) as f:
        return json.load(f)


def _load_round185_37ary_stage3():
    """Load the Round 185 37-ary staged signatures JSON with an
    explicit parent-relative path: the pooled analysis grounds
    the Round 185 reading (45 successes over 468 trials) in
    this shipped artifact, not in a copied number."""
    path = (Path(__file__).resolve().parent.parent / "round_185"
            / "csidh_seasign_78bit_37alphabet_stage3_signatures.json")
    if not path.exists():
        raise FileNotFoundError(
            f"Round 185 37-ary stage-3 missing: {path}")
    with open(path) as f:
        return json.load(f)


def _load_round186_seed1763_stage1():
    """Load the Round 186 37-ary staged stage-1 JSON with an
    explicit parent-relative path: the pooled analysis grounds
    the seed 1763 reading (45 successes over 459 trials) in
    this shipped artifact, not in a copied number."""
    path = (Path(__file__).resolve().parent.parent / "round_186"
            / "csidh_seasign_78bit_acceptance_probe_seed1763_"
            "stage1_fresh78_seed1763.json")
    if not path.exists():
        raise FileNotFoundError(
            f"Round 186 seed 1763 stage-1 missing: {path}")
    with open(path) as f:
        return json.load(f)


def csidh_seasign_78bit_acceptance_probe_seed1764_demo() -> dict:
    t0 = time.time()
    assert _is_prime(P78), "78-bit prime must be prime"
    assert _is_prime_mr(P78, PRIMALITY_BASES_EXT), \
        "78-bit prime must pass the thirteen-base check"
    assert _is_prime_mr(P78, PRIMALITY_BASES_7), \
        "78-bit prime must pass the seven-base check"
    assert P78 % 4 == 3, "prime must be 3 mod 4"
    assert abs(EXPECTED_ACCEPTANCE - (205 / 245) ** 14) < 1e-12
    base_j78 = _j_invariant(E0, P78)
    assert base_j78 == 1728, "78-bit base curve j-invariant"
    t_setup = time.time()

    # --- Cross-check the Round 174 shipped class data live.
    cls = _load_class_data()
    assert cls["prime"] == P78
    assert cls["class_number_floor_order"] == 940996953375
    assert cls["class_number_max_order"] == 313665651125
    assert cls["class_number_floor_order"] \
        == 3 * cls["class_number_max_order"], "conductor ratio 3x"
    assert cls["class_group_floor_order"]["structure"].startswith(
        "cyclic")
    assert cls["prime_ideal_orders"]["11"] == 12546626045
    assert min(cls["prime_ideal_orders"].values()) == 12546626045
    assert 313665651125 // 12546626045 == 25
    assert 940996953375 // 12546626045 == 75
    # Round 174 key-exchange constants must survive any
    # rename transform unchanged: both contain the digit
    # run 1782. The Round 174 shared j lives in the class
    # data JSON; the 17-alphabet shared j in its stage-1
    # key-exchange JSON (repo-local).
    assert cls["key_exchange"]["key_exchange_shared_j"] \
        == KEX_SHARED_J_ROUND174
    assert cls["key_exchange"]["key_exchange_shared_j"] \
        == 75178235208152955901493
    kex17_path = (Path(__file__).resolve().parent.parent / "round_175"
                  / "csidh_seasign_78bit_17alphabet_stage1_kex.json")
    with open(kex17_path) as f:
        kex17 = json.load(f)
    assert kex17["key_exchange_shared_j"] \
        == KEX_SHARED_J_17ALPHABET
    assert kex17["key_exchange_shared_j"] \
        == 52390610343570529733709
    t_class = time.time()

    # --- Load the staged artifacts. The heavy work (45 real
    # signatures at ~13 trials each) was done by the
    # restart-safe staged driver; the demo re-checks the
    # staged numbers and runs a small live set below.
    s78 = _load_stage("stage1_fresh78_seed1764.json")
    analysis = _load_stage("stage2_analysis.json")
    # --- Ground the Round 185 37-ary reading in its shipped
    # staged stage-3 JSON, not in a copied number: 45
    # signatures over 468 trials at the 37-ary parameters
    # with the fixed secrets.
    s37 = _load_round185_37ary_stage3()
    assert s37["total_signatures"] == 45
    assert s37["total_trials"] == ROUND185_37ARY_TRIALS
    assert s37["verify_ok"] == 45
    assert abs(s37["acceptance_rate"] - 45 / 468) < 0.001
    assert abs(s37["expected_acceptance_rate"]
               - EXPECTED_ACCEPTANCE) < 0.001
    assert s37["challenge_digit_min"] == -18
    assert s37["challenge_digit_max"] == 18
    # --- Ground the Round 186 37-ary reading in its shipped
    # staged stage-1 JSON, not in a copied number: 45
    # signatures over 459 trials with the first fresh secret
    # (seed 1763).
    s1763 = _load_round186_seed1763_stage1()
    assert s1763["total_signatures"] == 45
    assert s1763["total_trials"] == ROUND186_37ARY_TRIALS
    assert s1763["verify_ok"] == 45
    assert s1763["seed"] == 1763
    assert s1763["secret"] == FRESH_SECRET_1763
    assert abs(s1763["acceptance_rate"] - 45 / 459) < 0.001
    assert abs(s1763["expected_acceptance_rate"]
               - EXPECTED_ACCEPTANCE) < 0.001
    t_load = time.time()

    # --- Fresh secret must be genuinely fresh: different
    # from all three old signing secrets and from the old
    # key exchange secret at this prime.
    assert s78["secret"] == FRESH_SECRET_78
    for old in OLD_SECRETS.values():
        assert s78["secret"] != old
    assert s78["secret"] != OLD_KEX_ALICE_78
    assert s78["secret"] != FRESH_SECRET_1754
    assert s78["secret"] != FRESH_SECRET_1755
    assert s78["secret"] != FRESH_SECRET_1756
    assert s78["secret"] != FRESH_SECRET_1757
    assert s78["secret"] != FRESH_SECRET_1758
    assert s78["secret"] != FRESH_SECRET_1759
    assert s78["secret"] != FRESH_SECRET_1760
    assert s78["secret"] != FRESH_SECRET_1761
    assert s78["secret"] != FRESH_SECRET_1762
    assert s78["secret"] != FRESH_SECRET_1763
    assert FRESH_SECRETS_BY_SEED[1764] == FRESH_SECRET_78
    assert FRESH_SECRETS_BY_SEED[SEED] == s78["secret"]
    assert s78["prime"] == P78

    # --- Re-derive the staged acceptance rate from its
    # trial count. Every float comparison uses a tolerance,
    # never exact ==: staged values are rounded on disk
    # and re-derived floats can differ by ~1 ULP across
    # Python versions.
    assert s78["total_signatures"] == 45
    assert s78["verify_ok"] == 45
    assert abs(s78["acceptance_rate"]
               - 45 / s78["total_trials"]) < 0.001
    assert abs(s78["expected_acceptance_rate"]
               - EXPECTED_ACCEPTANCE) < 0.001
    assert len(s78["trace"]["trials"]) == s78["total_trials"]
    assert sum(1 for t in s78["trace"]["trials"]
               if not t["failed_positions"]) == 45
    t_recheck = time.time()

    def _reading_round185_37ary():
        return [(n, k, _expected_acceptance(r, a))
                for (_al, r, a, n, k) in ROUND185_READING_78]

    def _readings_round185_plus_1763():
        rows = _reading_round185_37ary()
        rows.append((s1763["total_trials"], 45, EXPECTED_ACCEPTANCE))
        return rows

    def _readings_round185_plus_1763_plus_1764():
        rows = _readings_round185_plus_1763()
        rows.append((s78["total_trials"], 45, EXPECTED_ACCEPTANCE))
        return rows

    pooled_37ary_round185_plus_1763 = _pooled_test(
        _readings_round185_plus_1763())
    pooled_37ary_round185_plus_1763_plus_1764 = _pooled_test(
        _readings_round185_plus_1763_plus_1764())
    pooled_37ary_round185 = _pooled_test(
        _reading_round185_37ary())
    for key, recomputed in (
            ("pooled_37ary_round185_plus_1763_plus_1764",
             pooled_37ary_round185_plus_1763_plus_1764),
            ("pooled_37ary_round185_plus_1763",
             pooled_37ary_round185_plus_1763),
            ("pooled_37ary_round185", pooled_37ary_round185)):
        stored = analysis[key]
        assert stored["trials"] == recomputed["trials"]
        assert stored["successes"] == recomputed["successes"]
        assert abs(stored["z"] - recomputed["z"]) < 0.05
        assert abs(stored["expected_successes"]
                   - recomputed["expected_successes"]) < 0.5

    # --- Re-derive the rejection decomposition from the
    # staged trace and compare with the staged analysis.
    # The digit range is the corrected-offset check: min
    # -18, max 18, and digits -18 and 18 must both appear.
    dec78 = _decompose_trace(s78["trace"], "fresh78_seed1764")
    assert dec78["challenge_digit_min"] == -18
    assert dec78["challenge_digit_max"] == 18
    assert dec78["challenge_digit_counts"][0] > 0, \
        "digit -18 must appear in the staged challenges"
    assert dec78["challenge_digit_counts"][36] > 0, \
        "digit 18 must appear in the staged challenges"
    stored = analysis["decomposition_78"]
    assert stored["per_position_rejection_counts"] \
        == dec78["per_position_rejection_counts"]
    assert stored["challenge_digit_counts"] \
        == dec78["challenge_digit_counts"]
    assert abs(stored["chi2_positions_vs_uniform_df13"]
               - dec78["chi2_positions_vs_uniform_df13"]) < 0.5
    assert abs(stored["challenge_digit_chi2_vs_uniform"]
               - dec78["challenge_digit_chi2_vs_uniform"]) < 0.5
    t_decomp = time.time()

    # --- Live set: re-verify one staged signature (fresh
    # group action, staged curve only as input), and one
    # live tamper check (wrong message on the first staged
    # signature must reject).
    entry = s78["signatures"][0]
    sig = _sig_from_json(entry)
    pk_curve = tuple(s78["public_curve"])
    message = s78["messages"][0]
    ok = probe_verify(pk_curve, message, sig, P78)
    assert ok, "staged signature 0 must verify live"
    tamper_message = probe_verify(
        pk_curve, message + " (forged)", sig, P78)
    assert not tamper_message, "forged message must be rejected"
    t_live = time.time()

    verdict = analysis["verdict"]
    assert verdict in (
        "above-expected 37-ary reading does not follow fresh keys",
        "both fresh secrets read above expected like the Round 185 reading",
        "inconclusive"), verdict
    return {
        "scheme": (
            "SeaSign acceptance probe at the 78-bit prime "
            "(Round 187): fresh-secret 37-ary signing "
            "at (R, A) = (122, 102), rejection decomposition, "
            "pooled significance"),
        "prime_78": P78,
        "prime_bits_78": P78.bit_length(),
        "primality_bases": list(PRIMALITY_BASES),
        "primality_bases_extended": list(PRIMALITY_BASES_EXT),
        "primality_bases_seven": list(PRIMALITY_BASES_7),
        "primality_note": (
            "twelve prime bases 2..37 are deterministic below "
            "318665857834031151167461 (Sorenson-Webster); "
            "the prime is inside that bound, cross-checked "
            "with the thirteen bases 2..41 and with the seven "
            "bases 2, 3, 5, 7, 11, 13, 17"),
        "class_data": {
            "acting_group_order_floor": 940996953375,
            "class_number_max_order": 313665651125,
            "conductor_ratio": 3,
            "smallest_ideal_order_l11": 12546626045,
            "h_max_over_l11": 25,
            "h_floor_over_l11": 75,
            "source": "Round 174 shipped JSON, cross-checked live",
        },
        "expected_acceptance_rate": round(EXPECTED_ACCEPTANCE, 4),
        "expected_acceptance_formula": "(205/245)^14",
        "expected_acceptance_recomputed": EXPECTED_ACCEPTANCE,
        "fresh_secret_78": FRESH_SECRET_78,
        "fresh_seed_78": FRESH_SEED_78,
        "fresh78_total_trials": s78["total_trials"],
        "fresh78_acceptance_rate": s78["acceptance_rate"],
        "fresh78_mean_sign_seconds": s78["mean_sign_seconds"],
        "fresh78_max_sign_seconds": s78["max_sign_seconds"],
        "fresh78_verify_ok": s78["verify_ok"],
        "fresh78_none_commitments": s78["trace"]["none_commitments"],
        "fresh78_staged_seconds": s78["elapsed_seconds"],
        "fresh78_digit_min": dec78["challenge_digit_min"],
        "fresh78_digit_max": dec78["challenge_digit_max"],
        "fresh78_digit_minus18_count":
            dec78["challenge_digit_counts"][0],
        "fresh78_digit_plus18_count":
            dec78["challenge_digit_counts"][36],
        "round185_37ary_total_trials": ROUND185_37ARY_TRIALS,
        "round185_37ary_acceptance_rate":
            round(45 / ROUND185_37ARY_TRIALS, 4),
        "round185_37ary_stage3_acceptance_rate":
            s37["acceptance_rate"],
        "round185_37ary_single_z": round(
            (45 - ROUND185_37ARY_TRIALS * EXPECTED_ACCEPTANCE)
            / math.sqrt(ROUND185_37ARY_TRIALS
                        * EXPECTED_ACCEPTANCE
                        * (1.0 - EXPECTED_ACCEPTANCE)), 2),
        "seed1754_19ary_acceptance_rate":
            round(45 / SEED1754_19ARY_TRIALS, 4),
        "seed1755_19ary_acceptance_rate":
            round(45 / SEED1755_19ARY_TRIALS, 4),
        "seed1763_37ary_total_trials": ROUND186_37ARY_TRIALS,
        "seed1763_37ary_acceptance_rate":
            round(45 / ROUND186_37ARY_TRIALS, 4),
        "seed1763_37ary_stage1_acceptance_rate":
            s1763["acceptance_rate"],
        "seed1763_37ary_single_z": round(
            (45 - ROUND186_37ARY_TRIALS * EXPECTED_ACCEPTANCE)
            / math.sqrt(ROUND186_37ARY_TRIALS
                        * EXPECTED_ACCEPTANCE
                        * (1.0 - EXPECTED_ACCEPTANCE)), 2),
        "pooled_37ary_round185": pooled_37ary_round185,
        "pooled_37ary_round185_plus_1763":
            pooled_37ary_round185_plus_1763,
        "pooled_37ary_round185_plus_1763_plus_1764":
            pooled_37ary_round185_plus_1763_plus_1764,
        "decomposition_78": dec78,
        "live_signatures_reverified": [
            {"stage": "fresh78_seed1764", "verified": ok}],
        "live_tamper_message_rejected": not tamper_message,
        "verdict": verdict,
        "verdict_evidence": analysis["verdict_evidence"],
        "next_test_if_inconclusive": analysis["next_test"],
        "setup_seconds": round(t_setup - t0, 3),
        "class_check_seconds": round(t_class - t_setup, 3),
        "load_staged_seconds": round(t_load - t_class, 3),
        "recheck_staged_seconds": round(t_recheck - t_load, 3),
        "decomposition_seconds": round(t_decomp - t_recheck, 3),
        "live_seconds": round(t_live - t_decomp, 3),
        "total_seconds": round(time.time() - t0, 1),
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "csidh_seasign_78bit_acceptance_probe_seed1764_" + n)
            for n in ("stage1_fresh78_seed1764.json",
                      "stage2_analysis.json")],
        "remaining_toy_simplifications": (
            "challenge space only 37^14 (~72.9 bits), still "
            "toy next to production SeaSign; two fresh secrets "
            "cannot prove a key effect absent in general, they "
            "only show whether these fresh keys read above "
            "expected or normal; class numbers and ideal orders "
            "are not re-derived here"),
    }


def demo() -> dict:
    """Short alias for the staged demo: loads the shipped
    staged JSONs, re-derives the acceptance rate, pooled
    tests and rejection decomposition, verifies the
    corrected challenge-digit range, and runs a small live
    set (re-verification of one staged signature, one live
    tamper check)."""
    return csidh_seasign_78bit_acceptance_probe_seed1764_demo()


if __name__ == "__main__":
    # Running the file directly (python3 <module>.py) needs
    # the repo root on sys.path for the package import.
    _repo_root = os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))))
    if _repo_root not in sys.path:
        sys.path.insert(0, _repo_root)
    _result = demo()
    print("SeaSign 78-bit acceptance probe, fresh secret "
          "(Round 187):")
    print(f"  expected acceptance: "
          f"{_result['expected_acceptance_rate']}")
    print(f"  fresh 78-bit seed 1764: "
          f"{_result['fresh78_acceptance_rate']} "
          f"over {_result['fresh78_total_trials']} trials")
    print(f"  digit range: {_result['fresh78_digit_min']}.."
          f"{_result['fresh78_digit_max']}, "
          f"-18 count {_result['fresh78_digit_minus18_count']}, "
          f"18 count {_result['fresh78_digit_plus18_count']}")
    print(f"  round 185 37-ary fixed secret: "
          f"{_result['round185_37ary_acceptance_rate']} "
          f"over {_result['round185_37ary_total_trials']} trials, "
          f"z={_result['round185_37ary_single_z']}")
    print(f"  pooled 37-ary round185+1763: "
          f"z={_result['pooled_37ary_round185_plus_1763']['z']}, "
          f"p={_result['pooled_37ary_round185_plus_1763']['p_two_sided']}")
    print(f"  pooled 37-ary round185+1763+1764: "
          f"z={_result['pooled_37ary_round185_plus_1763_plus_1764']['z']}, "
          f"p={_result['pooled_37ary_round185_plus_1763_plus_1764']['p_two_sided']}")
    print(f"  pooled 37-ary round185 only: "
          f"z={_result['pooled_37ary_round185']['z']}, "
          f"p={_result['pooled_37ary_round185']['p_two_sided']}")
    print(f"  verdict: {_result['verdict']}")
    print(f"  live reverify: "
          f"{_result['live_signatures_reverified']}, tamper "
          f"rejected: {_result['live_tamper_message_rejected']}")
    print(f"  total seconds: {_result['total_seconds']}")
