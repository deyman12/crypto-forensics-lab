"""
SeaSign acceptance probe at the 76-bit prime: is the repeated
low measured acceptance key-specific, prime-specific,
systematic, or fluctuation? (Round 175.)

Background. At the 76-bit prime (p = 54311140569212850703379)
measured SeaSign acceptance ran low three rounds in a row,
always in the same direction: Round 172 (23-ary): 0.0554
measured vs 0.0655 expected over 812 trials; Round 173
(25-ary): 0.0548 measured vs 0.0689 expected over 821 trials;
Round 174 (27-ary): 0.0648 measured vs 0.0719 expected over
694 trials. Each round individually is within about 1.6 sigma
of expected, but three lows in a row is a real pattern with
no mechanism found. A Round 173 control probe (0/40
commitment failures) already ruled out the None-commitment
mechanism. All three rounds used the same three signing
secrets (all-minus-2, all-plus-2, mixed) and the same key
exchange key pair at this prime. At the 62-bit prime
(p = 2982653664078908819) the same rounds read normal or
high (Round 172: 0.0643 vs 0.0655; Round 173: 0.0723 vs
0.0689; Round 174: 0.0909 vs 0.0719).

Pooled old readings, recomputed here from the staged trial
counts (not copied from any brief). At the 76-bit prime the
three old readings total 135 successes over 2327 trials
against 159.64 expected successes, variance 148.67, z = -2.02
(two-sided p about 0.043). At the 62-bit prime the three old
readings total 135 successes over 1817 trials against 124.29
expected successes, z = +1.00 (two-sided p about 0.32). So
before this probe the 76-bit pattern is already a 2.0 sigma
pooled deficit, while the 62-bit control is unremarkable.
This probe adds fresh-secret data at both primes to decide
whether the deficit follows the key, the prime, or neither.

Tests, all at the 27-ary parameters (R, A) = (87, 72),
expected acceptance (145/175)^14 = 0.07188 (recomputed from
the formula in this module, not copied from any brief):
1. Fresh secret at the 76-bit prime: a new secret key pair
   from seed 1751, 45 signatures, acceptance measured.
   If fresh secrets read normal, the low pattern was
   key-specific (or fluctuation). If fresh secrets also read
   low, it is prime-specific or systematic.
2. Matched control at the 62-bit prime: a fresh secret key
   pair from seed 1752, 45 signatures at the same 27-ary
   parameters, acceptance measured. This separates a prime
   effect from a protocol-wide effect.
3. Rejection decomposition for both primes: for rejected
   commitments, which digit positions caused the rejection,
   per-position rejection rates, and the distribution of the
   challenge digits vs uniform. Rejections should be uniform
   across the 14 positions and challenge digits uniform over
   the 27 values; concentration would point at a mechanism.
4. Pooled significance: the three old 76-bit readings plus
   the new fresh-secret reading (and the matching 62-bit
   readings) combined into one pooled test per prime, with
   the pooled gap, its z-score, and a verdict.

The isogeny machinery is a prime-parameterized copy of the
Round 174 helpers at the 76-bit prime (the same code serves
both primes here, with the prime threaded through every
helper instead of read from a module global), with ONE
correction. The Round 174 76-bit module maps the challenge
hash to base-27 digits with an offset of -12, giving digits
in {-12..14}, not the intended {-13..13}: its staged
signatures contain the digit 14 twenty-two times and never
-13. Every other alphabet module is correct (the 62-bit
27-ary module uses -13), so the 76-bit 27-ary module is the
only one with this off-by-one, apparently copied from the
25-ary module where -12 is correct. This probe uses the
corrected offset -13 at BOTH primes, matching the 62-bit
27-ary module, so the two fresh-secret runs are matched
controls under one mapping. The defect cannot explain the
low readings: under the buggy mapping the widest shift is
|e_i - sk_i| = 16 (only when e_i = 14 and sk_i = -2), which
shrinks the per-position acceptance from 145/175 to 144/175
for that one (e, sk) pair, and the exact expected acceptance
for the three old secrets is 0.07163 (all-minus-2), 0.07188
(all-plus-2), and 0.07185 (mixed), mean about 0.07179 vs
the nominal 0.07188, a 0.14 percent relative shift, or 49.82
vs 49.89 expected successes over the 694 Round 174 trials,
against an observed deficit of about 4.9 successes. The
Round 172 and 173 low readings used correct mappings
anyway. The signing and verification logic, the challenge
hash (SHA-256 over "commitment_j|message"), and the
rejection rule (accept iff every coordinate of
z = r + e - sk lies in [-72, 72]) are otherwise unchanged. The staged
driver lives in the Round 175 stage directory (NOT /tmp,
which VM restarts clear); each signing stage checkpoints
after each signature so a restart resumes from the last
completed signature, with a per-signature RNG derived from
the stage seed so resumed runs reproduce the same
signatures. The demo loads the shipped staged artifacts
and runs a small live set (re-verification of one staged
signature per prime, one live tamper check) in tens of
seconds.

Expected acceptances used in this module are all recomputed
from the formula expected = ((2A + 1) / (2R + 1))^14, and
cross-checked against the previous round's staged module:
27-ary at (87, 72) gives (145/175)^14 = 0.07188; 25-ary at
(80, 66) gives (133/161)^14 = 0.0689; 23-ary at (73, 60)
gives (121/147)^14 = 0.0655. The earlier brief value of
about 0.0607 for the 25-ary case was wrong and is not used
anywhere here.

Remaining toy simplifications, disclosed. The challenge
space is 27^14 (~66.6 bits), still toy next to production
SeaSign. The class numbers and ideal orders are NOT
re-derived here; this probe reuses the two primes whose
exact class-group data was established in earlier rounds
and checks only primality and the p + 1 factorisations
live. Acceptance is proven secret-independent by the
rejection-sampling argument (R - A = 15 is the maximum
possible |e_i - sk_i|), so any key-specific reading would
itself need a mechanism outside that argument, such as a
commitment-side effect; the decomposition test is designed
to look for one. A single fresh secret per prime cannot
prove a key effect is absent in general; it can only show
whether this fresh key reads low or normal, which is the
discriminating observation the task asks for.
"""

import hashlib
import json
import math
import os
import random
import sys
import time

P76 = 54311140569212850703379
P62 = 2982653664078908819
ELLS = [3, 5, 7, 11, 13, 17, 19, 23, 29, 37, 41, 47, 53, 61]
TWIST_D = 2
E0 = (0, 1, 0)

SK_BOUND = 2
R_BOUND = 87
A_BOUND = 72
CHALLENGE_BASE = 27
CHALLENGE_POSITIONS = len(ELLS)
CHALLENGE_SPACE = CHALLENGE_BASE ** CHALLENGE_POSITIONS


def _expected_acceptance(r_bound, a_bound):
    """Expected SeaSign acceptance from the formula, with
    the challenge alphabet fixed at 27-ary and 14 positions:
    ((2A + 1) / (2R + 1))^14. Every expected value in this
    module is computed through this function."""
    return ((2 * a_bound + 1) / (2 * r_bound + 1)) \
        ** CHALLENGE_POSITIONS


EXPECTED_ACCEPTANCE = _expected_acceptance(R_BOUND, A_BOUND)
EXPECTED_ACCEPTANCE_25ARY = _expected_acceptance(80, 66)
EXPECTED_ACCEPTANCE_23ARY = _expected_acceptance(73, 60)

# Miller-Rabin bases. The twelve prime bases 2..37 are
# deterministic below 318665857834031151167461
# (Sorenson-Webster); both primes here are inside that
# bound, so primality rests on them. The seven-base
# pattern of Rounds 158/159 is deterministic only for
# n < 3474749660383 and is not used as the claim here.
BASES_12 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
BASES_13 = BASES_12 + [41]
MR12_BOUND = 318665857834031151167461
PRIMALITY_BASES = BASES_12
PRIMALITY_BASES_EXT = BASES_13

# Fresh secrets, first draw of random.Random(seed) sampling
# in [-2, 2]^14. Both differ from the three old signing
# secrets (all-minus-2, all-plus-2, mixed) and from the old
# key exchange secrets at their prime.
FRESH_SEED_76 = 1751
FRESH_SECRET_76 = [-2, 0, -1, -1, 1, -1, 0, 0, -1, 0, 2, -2, 1, 0]
FRESH_SEED_62 = 1752
FRESH_SECRET_62 = [-1, -2, -2, 0, -1, 2, 2, 2, -2, -1, -2, 0, 1, 0]
OLD_SECRETS = {
    "all_minus2": [-2] * 14,
    "all_plus2": [2] * 14,
    "mixed": [2, -2, 1, -1, 0, 2, -2, 1, 0, -1, 2, -1, 2, -1],
}
OLD_KEX_ALICE_76 = [1, 0, -2, 1, 2, -1, 0, 1, -1, 2, 0, -2, 1, 2]
OLD_KEX_ALICE_62 = [2, -1, 1, 0, 1, -2, 1, -1, 2, 0, 1, -2, 1, 0]

# Old readings: (alphabet, R, A, trials, successes). Trials
# and successes are copied from the staged stage-3 JSONs of
# Rounds 172-174 at each prime; the expected acceptance for
# each row is recomputed from the formula, never copied.
# Row order: 23-ary, 25-ary, 27-ary.
OLD_READINGS_76 = [
    (23, 73, 60, 812, 45),
    (25, 80, 66, 821, 45),
    (27, 87, 72, 694, 45),
]
OLD_READINGS_62 = [
    (23, 73, 60, 700, 45),
    (25, 80, 66, 622, 45),
    (27, 87, 72, 495, 45),
]

# Sanity: the acceptance window must satisfy R - A = 15,
# the maximum possible |e_i - sk_i| with e_i in {-13..13}
# and sk_i in [-2, 2]; otherwise the accepted response
# would not be exactly uniform and secret-independent.
assert R_BOUND - A_BOUND == 15
assert CHALLENGE_BASE // 2 == 13
assert P76 + 1 == 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 \
    * 37 * 41 * 47 * 53 * 61 * 131 * 139
assert P62 + 1 == 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 \
    * 37 * 41 * 47 * 53 * 61
assert P76.bit_length() == 76
assert P62.bit_length() == 62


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
    """Base-27 challenge: SHA-256 -> integer mod 27^14 ->
    14 base-27 digits mapped to {-13, -12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}."""
    digest = hashlib.sha256(
        f"{commitment_j}|{message}".encode()).digest()
    n = int.from_bytes(digest, "big") % CHALLENGE_SPACE
    e = []
    for _ in range(CHALLENGE_POSITIONS):
        e.append((n % CHALLENGE_BASE) - 13)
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
# 27-ary challenge space, R = 87, A = 72, at either prime.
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
    """Sign with rejection sampling at (R, A) = (87, 72),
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
    digit histogram over all trials vs uniform over the 27
    values (chi-square pooled over positions). Expected
    values under the null: per-coordinate acceptance is
    (2A + 1) / (2R + 1) = 145/175, so the per-coordinate
    failure probability is 30/175 = 0.17143, the expected
    failed count per rejected trial is
    14 * (30/175) / (1 - 0.07188) = 2.59, the expected per-position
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
            digit_counts[v + 13] += 1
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
        "challenge_digit_chi2_df": 26,
    }


def _load_stage(name):
    path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "csidh_seasign_76bit_acceptance_probe_" + name)
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"staged artifact missing: {path} - run the staged "
            "driver first")
    with open(path) as f:
        return json.load(f)


def csidh_seasign_76bit_acceptance_probe_demo() -> dict:
    t0 = time.time()
    assert _is_prime(P76), "76-bit prime must be prime"
    assert _is_prime_mr(P76, PRIMALITY_BASES_EXT), \
        "76-bit prime must pass the thirteen-base check"
    assert _is_prime(P62), "62-bit prime must be prime"
    assert _is_prime_mr(P62, PRIMALITY_BASES_EXT), \
        "62-bit prime must pass the thirteen-base check"
    assert P76 % 4 == 3 and P62 % 4 == 3, "primes must be 3 mod 4"
    assert abs(EXPECTED_ACCEPTANCE - (145 / 175) ** 14) < 1e-12
    assert abs(EXPECTED_ACCEPTANCE_25ARY - (133 / 161) ** 14) < 1e-12
    assert abs(EXPECTED_ACCEPTANCE_23ARY - (121 / 147) ** 14) < 1e-12
    base_j76 = _j_invariant(E0, P76)
    base_j62 = _j_invariant(E0, P62)
    assert base_j76 == 1728, "76-bit base curve j-invariant"
    assert base_j62 == 1728, "62-bit base curve j-invariant"
    t_setup = time.time()

    # --- Load the staged artifacts. The heavy work (45 real
    # signatures per prime at ~14 trials each) was done by
    # the restart-safe staged driver; the demo re-checks the
    # staged numbers and runs a small live set below.
    s76 = _load_stage("stage1_fresh76.json")
    s62 = _load_stage("stage2_fresh62.json")
    analysis = _load_stage("stage3_analysis.json")
    t_load = time.time()

    # --- Fresh secrets must be genuinely fresh: different
    # from all three old signing secrets and from the old
    # key exchange secrets at their prime.
    assert s76["secret"] == FRESH_SECRET_76
    assert s62["secret"] == FRESH_SECRET_62
    for old in OLD_SECRETS.values():
        assert s76["secret"] != old
        assert s62["secret"] != old
    assert s76["secret"] != OLD_KEX_ALICE_76
    assert s62["secret"] != OLD_KEX_ALICE_62
    assert s76["prime"] == P76 and s62["prime"] == P62

    # --- Re-derive each staged acceptance rate from its
    # trial count, and each staged pooled test from its
    # readings. Every float comparison uses a tolerance,
    # never exact ==: staged values are rounded on disk
    # and re-derived floats can differ by ~1 ULP across
    # Python versions.
    for staged in (s76, s62):
        assert staged["total_signatures"] == 45
        assert staged["verify_ok"] == 45
        assert abs(staged["acceptance_rate"]
                   - 45 / staged["total_trials"]) < 0.001
        assert abs(staged["expected_acceptance_rate"]
                   - EXPECTED_ACCEPTANCE) < 0.001
        assert len(staged["trace"]["trials"]) \
            == staged["total_trials"]
        assert sum(1 for t in staged["trace"]["trials"]
                   if not t["failed_positions"]) == 45
    t_recheck = time.time()

    def _readings(old, staged):
        rows = [(n, k, _expected_acceptance(r, a))
                for (_al, r, a, n, k) in old]
        rows.append((staged["total_trials"], 45,
                     EXPECTED_ACCEPTANCE))
        return rows

    pooled_76 = _pooled_test(_readings(OLD_READINGS_76, s76))
    pooled_62 = _pooled_test(_readings(OLD_READINGS_62, s62))
    pooled_76_old = _pooled_test(
        [(n, k, _expected_acceptance(r, a))
         for (_al, r, a, n, k) in OLD_READINGS_76])
    pooled_62_old = _pooled_test(
        [(n, k, _expected_acceptance(r, a))
         for (_al, r, a, n, k) in OLD_READINGS_62])
    for key, recomputed in (
            ("pooled_76_old_plus_new", pooled_76),
            ("pooled_62_old_plus_new", pooled_62),
            ("pooled_76_old", pooled_76_old),
            ("pooled_62_old", pooled_62_old)):
        stored = analysis[key]
        assert stored["trials"] == recomputed["trials"]
        assert stored["successes"] == recomputed["successes"]
        assert abs(stored["z"] - recomputed["z"]) < 0.05
        assert abs(stored["expected_successes"]
                   - recomputed["expected_successes"]) < 0.5

    # --- Re-derive the rejection decomposition from the
    # staged traces and compare with the staged analysis.
    dec76 = _decompose_trace(s76["trace"], "fresh76")
    dec62 = _decompose_trace(s62["trace"], "fresh62")
    for key, recomputed in (("decomposition_76", dec76),
                            ("decomposition_62", dec62)):
        stored = analysis[key]
        assert stored["per_position_rejection_counts"] \
            == recomputed["per_position_rejection_counts"]
        assert stored["challenge_digit_counts"] \
            == recomputed["challenge_digit_counts"]
        assert abs(stored["chi2_positions_vs_uniform_df13"]
                   - recomputed["chi2_positions_vs_uniform_df13"]) \
            < 0.5
        assert abs(stored["challenge_digit_chi2_vs_uniform"]
                   - recomputed["challenge_digit_chi2_vs_uniform"]) \
            < 0.5
    t_decomp = time.time()

    # --- Live set: re-verify one staged signature per
    # prime (fresh group action, staged curves only as
    # inputs), and one live tamper check (wrong message on
    # the first fresh 76-bit signature must reject).
    live_reverify = []
    for staged, p, name in ((s76, P76, "fresh76"),
                            (s62, P62, "fresh62")):
        entry = staged["signatures"][0]
        sig = _sig_from_json(entry)
        pk_curve = tuple(staged["public_curve"])
        message = staged["messages"][0]
        ok = probe_verify(pk_curve, message, sig, p)
        assert ok, f"staged signature {name} 0 must verify live"
        live_reverify.append({"stage": name, "verified": ok})
    first76 = _sig_from_json(s76["signatures"][0])
    pk76 = tuple(s76["public_curve"])
    tamper_message = probe_verify(
        pk76, s76["messages"][0] + " (forged)", first76, P76)
    assert not tamper_message, "forged message must be rejected"
    t_live = time.time()

    verdict = analysis["verdict"]
    assert verdict in (
        "key-specific or fluctuation",
        "prime-specific or systematic at the 76-bit prime",
        "systematic protocol-wide",
        "inconclusive"), verdict
    return {
        "scheme": (
            "SeaSign acceptance probe at the 76-bit prime "
            "(Round 175): fresh-secret 27-ary signing at "
            "(R, A) = (87, 72) at the 76-bit and 62-bit "
            "primes, rejection decomposition, pooled "
            "significance"),
        "prime_76": P76,
        "prime_62": P62,
        "prime_bits_76": P76.bit_length(),
        "prime_bits_62": P62.bit_length(),
        "primality_bases": list(PRIMALITY_BASES),
        "primality_bases_extended": list(PRIMALITY_BASES_EXT),
        "primality_note": (
            "twelve prime bases 2..37 are deterministic below "
            "318665857834031151167461 (Sorenson-Webster); "
            "both primes are inside that bound, cross-checked "
            "with the thirteen bases 2..41"),
        "expected_acceptance_rate": round(EXPECTED_ACCEPTANCE, 4),
        "expected_acceptance_formula": "(145/175)^14",
        "expected_acceptance_recomputed": EXPECTED_ACCEPTANCE,
        "expected_acceptance_25ary_recomputed":
            EXPECTED_ACCEPTANCE_25ARY,
        "expected_acceptance_23ary_recomputed":
            EXPECTED_ACCEPTANCE_23ARY,
        "fresh_secret_76": FRESH_SECRET_76,
        "fresh_seed_76": FRESH_SEED_76,
        "fresh_secret_62": FRESH_SECRET_62,
        "fresh_seed_62": FRESH_SEED_62,
        "fresh76_total_trials": s76["total_trials"],
        "fresh76_acceptance_rate": s76["acceptance_rate"],
        "fresh76_mean_sign_seconds": s76["mean_sign_seconds"],
        "fresh76_max_sign_seconds": s76["max_sign_seconds"],
        "fresh76_verify_ok": s76["verify_ok"],
        "fresh76_none_commitments": s76["trace"]["none_commitments"],
        "fresh76_staged_seconds": s76["elapsed_seconds"],
        "fresh62_total_trials": s62["total_trials"],
        "fresh62_acceptance_rate": s62["acceptance_rate"],
        "fresh62_mean_sign_seconds": s62["mean_sign_seconds"],
        "fresh62_max_sign_seconds": s62["max_sign_seconds"],
        "fresh62_verify_ok": s62["verify_ok"],
        "fresh62_none_commitments": s62["trace"]["none_commitments"],
        "fresh62_staged_seconds": s62["elapsed_seconds"],
        "pooled_76_old": pooled_76_old,
        "pooled_62_old": pooled_62_old,
        "pooled_76_old_plus_new": pooled_76,
        "pooled_62_old_plus_new": pooled_62,
        "decomposition_76": dec76,
        "decomposition_62": dec62,
        "live_signatures_reverified": live_reverify,
        "live_tamper_message_rejected": not tamper_message,
        "verdict": verdict,
        "verdict_evidence": analysis["verdict_evidence"],
        "next_test_if_inconclusive": analysis["next_test"],
        "setup_seconds": round(t_setup - t0, 3),
        "load_staged_seconds": round(t_load - t_setup, 3),
        "recheck_staged_seconds": round(t_recheck - t_load, 3),
        "decomposition_seconds": round(t_decomp - t_recheck, 3),
        "live_seconds": round(t_live - t_decomp, 3),
        "total_seconds": round(time.time() - t0, 1),
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "csidh_seasign_76bit_acceptance_probe_" + n) for n in
            ("stage1_fresh76.json", "stage2_fresh62.json",
             "stage3_analysis.json")],
        "remaining_toy_simplifications": (
            "challenge space only 27^14 (~66.6 bits), still "
            "toy next to production SeaSign; one fresh secret "
            "per prime cannot prove a key effect absent in "
            "general, it only shows whether this fresh key "
            "reads low or normal; class numbers and ideal "
            "orders are not re-derived here"),
    }


def demo() -> dict:
    """Short alias for the staged demo: loads the shipped
    staged JSONs, re-derives the acceptance rates, pooled
    tests and rejection decomposition, and runs a small live
    set (re-verification of one staged signature per prime,
    one live tamper check)."""
    return csidh_seasign_76bit_acceptance_probe_demo()


if __name__ == "__main__":
    # Running the file directly (python3 <module>.py) needs
    # the repo root on sys.path for the package import.
    _repo_root = os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))))
    if _repo_root not in sys.path:
        sys.path.insert(0, _repo_root)
    _result = demo()
    print("SeaSign 76-bit acceptance probe demo (Round 175):")
    print(f"  expected acceptance: "
          f"{_result['expected_acceptance_rate']}")
    print(f"  fresh 76-bit: {_result['fresh76_acceptance_rate']} "
          f"over {_result['fresh76_total_trials']} trials")
    print(f"  fresh 62-bit: {_result['fresh62_acceptance_rate']} "
          f"over {_result['fresh62_total_trials']} trials")
    print(f"  pooled 76-bit old+new: "
          f"z={_result['pooled_76_old_plus_new']['z']}, "
          f"p={_result['pooled_76_old_plus_new']['p_two_sided']}")
    print(f"  pooled 62-bit old+new: "
          f"z={_result['pooled_62_old_plus_new']['z']}, "
          f"p={_result['pooled_62_old_plus_new']['p_two_sided']}")
    print(f"  verdict: {_result['verdict']}")
    print(f"  live reverify: "
          f"{_result['live_signatures_reverified']}, tamper "
          f"rejected: {_result['live_tamper_message_rejected']}")
    print(f"  total seconds: {_result['total_seconds']}")
