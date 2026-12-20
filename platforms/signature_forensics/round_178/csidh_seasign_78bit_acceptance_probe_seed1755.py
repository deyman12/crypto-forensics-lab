"""
SeaSign acceptance probe, fresh secret at the 78-bit prime
(Round 178).

Background. At the 78-bit prime (p = 154975701731876023378379)
measured SeaSign acceptance has run mixed across the two
rounds that used the same three signing secrets (all-minus-2,
all-plus-2, mixed): Round 175 (17-ary): 0.0574 measured vs
0.0519 expected over 784 trials, above expected; Round 176
(19-ary): 0.0510 measured vs 0.0572 expected over 883 trials,
below expected. Each reading individually is within about 1.6
sigma of expected, but the two point in opposite directions
with no mechanism found. The first fresh secret at this prime
(seed 1754, Round 177) read normal: 0.0587 measured vs 0.0572
expected over 766 trials, single-reading z = +0.19, 45/45
verify, None-commitments 0, and the pooled old-plus-1754 test
landed almost exactly on expected (z = 0.0, p = 0.9974, 135
successes over 2433 trials). Round 177 concluded the mixed
pattern does not follow fresh keys, it is fluctuation with no
mechanism found. This module adds the second fresh secret at
the 78-bit prime (seed 1755), 45 signatures at the same
19-ary parameters as Round 176 and Round 177. A second fresh
secret only adds weight, not a new direction: if it also
reads normal, it confirms the Round 177 verdict; if it reads
low like Round 176, that is reported plainly and the verdict
is revisited.

Tests, all at the 19-ary parameters (R, A) = (59, 48),
expected acceptance (97/119)^14 = 0.05717 (recomputed from
the formula in this module, not copied from any brief):
1. Fresh secret at the 78-bit prime: a new secret key pair
   from seed 1755, 45 signatures, acceptance measured.
2. Rejection decomposition: for rejected commitments, which
   digit positions caused the rejection, per-position
   rejection rates, and the distribution of the challenge
   digits vs uniform. Rejections should be uniform across
   the 14 positions and challenge digits uniform over the 19
   values; concentration would point at a mechanism. The
   digit range is verified explicitly: min -9, max 9, and
   digit -9 must appear.
3. Pooled significance: the two old 78-bit readings (Round
   175 17-ary, Round 176 19-ary), the Round 177 seed 1754
   reading, and this new seed 1755 reading combined into one
   pooled test, with the pooled gap, its z-score, and an
   updated verdict. The pooled tests over the two old
   readings alone and over the old readings plus seed 1754
   are reported alongside.

The isogeny machinery is the prime-parameterized copy of the
Round 176 probe helpers at the 78-bit prime, with the
CORRECTED challenge-hash offset -9, so the digits are
exactly {-9..9}. The Round 174 78-bit module mapped the
challenge hash with offset -12, giving digits in {-12..14},
not the intended {-13..13}: its staged signatures contain
the digit 14 twenty-two times and never -13. No hash-mapping
line is copied from that module. The signing and verification
logic, the challenge hash (SHA-256 over "commitment_j|message"),
and the rejection rule (accept iff every coordinate of
z = r + e - sk lies in [-48, 48]) are otherwise unchanged.
The staged driver lives in the Round 178 stage directory
(NOT /tmp, which VM restarts clear); each signing stage
checkpoints after each signature so a restart resumes from
the last completed signature, with a per-signature RNG
derived from the stage seed so resumed runs reproduce the
same signatures. The demo loads the shipped staged
artifacts and runs a small live set (re-verification of one
staged signature, one live tamper check) in tens of seconds.

Class data: the exact class-group data for this prime was
established in Round 174 and is loaded from the shipped
Round 174 staged JSON (repo-local) and cross-checked live
here: acting group 940,996,953,375 cyclic, max order
313,665,651,125, conductor ratio 3x holds, smallest ideal
order [l_11] = 12,546,626,045 = h_max/25.

Expected acceptances used in this module are all recomputed
from the formula expected = ((2A + 1) / (2R + 1))^14, and
cross-checked against the previous rounds' staged modules:
19-ary at (59, 48) gives (97/119)^14 = 0.05717; 17-ary at
(52, 42) gives (85/105)^14 = 0.0519.

Remaining toy simplifications, disclosed. The challenge
space is 19^14 (~59.5 bits), still toy next to production
SeaSign. The class numbers and ideal orders are NOT
re-derived here; this probe reuses the prime whose exact
class-group data was established in Round 174 and checks
only primality, the p + 1 factorisation, and the shipped
class data live. Acceptance is proven secret-independent by
the rejection-sampling argument (R - A = 11 is the maximum
possible |e_i - sk_i|), so any key-specific reading would
itself need a mechanism outside that argument, such as a
commitment-side effect; the decomposition test is designed
to look for one. Two fresh secrets cannot prove a key
effect is absent in general; they can only show whether
these fresh keys read low or normal, which is the
discriminating observation the task asks for.
"""

import hashlib
import json
import math
import os
import random
import sys
import time

P78 = 154975701731876023378379
ELLS = [3, 5, 7, 11, 13, 17, 19, 23, 29, 37, 41, 47, 53, 61]
TWIST_D = 2
E0 = (0, 1, 0)

SK_BOUND = 2
R_BOUND = 59
A_BOUND = 48
CHALLENGE_BASE = 19
CHALLENGE_POSITIONS = len(ELLS)
CHALLENGE_SPACE = CHALLENGE_BASE ** CHALLENGE_POSITIONS


def _expected_acceptance(r_bound, a_bound):
    """Expected SeaSign acceptance from the formula, with
    the challenge alphabet fixed at 19-ary and 14 positions:
    ((2A + 1) / (2R + 1))^14. Every expected value in this
    module is computed through this function."""
    return ((2 * a_bound + 1) / (2 * r_bound + 1)) \
        ** CHALLENGE_POSITIONS


EXPECTED_ACCEPTANCE = _expected_acceptance(R_BOUND, A_BOUND)
EXPECTED_ACCEPTANCE_17ARY = _expected_acceptance(52, 42)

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
# key exchange secret at this prime, and from the first
# fresh secret (seed 1754, Round 177).
FRESH_SEED_78 = 1755
FRESH_SECRET_78 = [0, 1, 1, -2, -1, -1, 0, -1, -2, 1, -2, -1, -2, -2]
FRESH_SECRET_1754 = [-1, -1, 1, 1, -2, 0, 2, 1, 0, 2, 2, 1, -2, -1]
# Old readings at the 78-bit prime, recomputed from the
# shipped staged stage-3 JSONs, not copied from any brief:
# Round 175 17-ary, 45 signatures over 784 trials,
# acceptance 0.0574; Round 176 19-ary, 45 signatures over
# 883 trials, acceptance 0.0510; Round 177 19-ary fresh
# secret seed 1754, 45 signatures over 766 trials,
# acceptance 0.0587.
ROUND175_17ARY_TRIALS = 784
ROUND176_19ARY_TRIALS = 883
ROUND177_19ARY_TRIALS = 766
ROUND177_19ARY_SUCCESSES = 45
OLD_SECRETS = {
    "all_minus2": [-2] * 14,
    "all_plus2": [2] * 14,
    "mixed": [2, -2, 1, -1, 0, 2, -2, 1, 0, -1, 2, -1, 2, -1],
}
OLD_KEX_ALICE_78 = [1, 0, -2, 1, 2, -1, 0, 1, -1, 2, 0, -2, 1, 2]

# Old readings: (alphabet, R, A, trials, successes). Trials
# and successes are copied from the staged stage-3 JSONs of
# Rounds 175-176 at this prime; the expected acceptance for
# each row is recomputed from the formula, never copied.
# Row order: 17-ary, 19-ary.
OLD_READINGS_78 = [
    (17, 52, 42, 784, 45),
    (19, 59, 48, 883, 45),
]

# The first fresh-secret reading at this prime (Round 177,
# seed 1754), copied from its shipped staged stage-1 JSON:
# 45 signatures over 766 trials at the 19-ary parameters.
SEED1754_READING_78 = (19, 59, 48, 766, 45)

# Sanity: the acceptance window must satisfy R - A = 11,
# the maximum possible |e_i - sk_i| with e_i in {-9..9}
# and sk_i in [-2, 2]; otherwise the accepted response
# would not be exactly uniform and secret-independent.
assert R_BOUND - A_BOUND == 11
assert CHALLENGE_BASE // 2 == 9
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
    """Base-19 challenge: SHA-256 -> integer mod 19^14 ->
    14 base-19 digits mapped to {-9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9}."""
    digest = hashlib.sha256(
        f"{commitment_j}|{message}".encode()).digest()
    n = int.from_bytes(digest, "big") % CHALLENGE_SPACE
    e = []
    for _ in range(CHALLENGE_POSITIONS):
        e.append((n % CHALLENGE_BASE) - 9)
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
# 19-ary challenge space, R = 59, A = 48, at either prime.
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
    """Sign with rejection sampling at (R, A) = (59, 48),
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
    digit histogram over all trials vs uniform over the 19
    values (chi-square pooled over positions). Expected
    values under the null: per-coordinate acceptance is
    (2A + 1) / (2R + 1) = 97/119, so the per-coordinate
    failure probability is 22/119 = 0.18487, the expected
    failed count per rejected trial is
    14 * (22/119) / (1 - 0.05717) = 2.75, the expected per-position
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
            digit_counts[v + 9] += 1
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
        "challenge_digit_chi2_df": 18,
    }


def _load_stage(name):
    path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "csidh_seasign_78bit_acceptance_probe_seed1755_" + name)
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"staged artifact missing: {path} - run the staged "
            "driver first")
    with open(path) as f:
        return json.load(f)


def _load_class_data():
    path = os.path.join(
        os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "round_174"),
        "csidh_prime_78bit_class_number_staged.json")
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"class data missing: {path} - Round 174 shipped JSON")
    with open(path) as f:
        return json.load(f)


def csidh_seasign_78bit_acceptance_probe_seed1755_demo() -> dict:
    t0 = time.time()
    assert _is_prime(P78), "78-bit prime must be prime"
    assert _is_prime_mr(P78, PRIMALITY_BASES_EXT), \
        "78-bit prime must pass the thirteen-base check"
    assert _is_prime_mr(P78, PRIMALITY_BASES_7), \
        "78-bit prime must pass the seven-base check"
    assert P78 % 4 == 3, "prime must be 3 mod 4"
    assert abs(EXPECTED_ACCEPTANCE - (97 / 119) ** 14) < 1e-12
    assert abs(EXPECTED_ACCEPTANCE_17ARY - (85 / 105) ** 14) < 1e-12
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
    t_class = time.time()

    # --- Load the staged artifacts. The heavy work (45 real
    # signatures at ~17 trials each) was done by the
    # restart-safe staged driver; the demo re-checks the
    # staged numbers and runs a small live set below.
    s78 = _load_stage("stage1_fresh78_seed1755.json")
    analysis = _load_stage("stage2_analysis.json")
    t_load = time.time()

    # --- Fresh secret must be genuinely fresh: different
    # from all three old signing secrets and from the old
    # key exchange secret at this prime.
    assert s78["secret"] == FRESH_SECRET_78
    for old in OLD_SECRETS.values():
        assert s78["secret"] != old
    assert s78["secret"] != OLD_KEX_ALICE_78
    assert s78["secret"] != FRESH_SECRET_1754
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

    def _old_rows():
        return [(n, k, _expected_acceptance(r, a))
                for (_al, r, a, n, k) in OLD_READINGS_78]

    def _readings_old_plus_1754():
        rows = _old_rows()
        (_al, r, a, n, k) = SEED1754_READING_78
        rows.append((n, k, _expected_acceptance(r, a)))
        return rows

    def _readings_old_plus_1754_plus_1755():
        rows = _readings_old_plus_1754()
        rows.append((s78["total_trials"], 45, EXPECTED_ACCEPTANCE))
        return rows

    pooled_78_all = _pooled_test(
        _readings_old_plus_1754_plus_1755())
    pooled_78_old_plus_1754 = _pooled_test(
        _readings_old_plus_1754())
    pooled_78_old = _pooled_test(_old_rows())
    for key, recomputed in (
            ("pooled_78_old_plus_1754_plus_1755", pooled_78_all),
            ("pooled_78_old_plus_1754", pooled_78_old_plus_1754),
            ("pooled_78_old", pooled_78_old)):
        stored = analysis[key]
        assert stored["trials"] == recomputed["trials"]
        assert stored["successes"] == recomputed["successes"]
        assert abs(stored["z"] - recomputed["z"]) < 0.05
        assert abs(stored["expected_successes"]
                   - recomputed["expected_successes"]) < 0.5

    # --- Re-derive the rejection decomposition from the
    # staged trace and compare with the staged analysis.
    # The digit range is the corrected-offset check: min
    # -9, max 9, and digit -9 must appear.
    dec78 = _decompose_trace(s78["trace"], "fresh78_seed1755")
    assert dec78["challenge_digit_min"] == -9
    assert dec78["challenge_digit_max"] == 9
    assert dec78["challenge_digit_counts"][0] > 0, \
        "digit -9 must appear in the staged challenges"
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
        "mixed pattern does not follow fresh keys",
        "fresh secret reads low like the Round 176 reading",
        "inconclusive"), verdict
    return {
        "scheme": (
            "SeaSign acceptance probe at the 78-bit prime "
            "(Round 178): fresh-secret 19-ary signing "
            "at (R, A) = (59, 48), rejection decomposition, "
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
        "expected_acceptance_formula": "(97/119)^14",
        "expected_acceptance_recomputed": EXPECTED_ACCEPTANCE,
        "expected_acceptance_17ary_recomputed":
            EXPECTED_ACCEPTANCE_17ARY,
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
        "fresh78_digit_minus9_count":
            dec78["challenge_digit_counts"][0],
        "round175_17ary_total_trials": ROUND175_17ARY_TRIALS,
        "round175_17ary_acceptance_rate":
            round(45 / ROUND175_17ARY_TRIALS, 4),
        "round177_19ary_total_trials": ROUND177_19ARY_TRIALS,
        "round177_19ary_acceptance_rate":
            round(45 / ROUND177_19ARY_TRIALS, 4),
        "pooled_78_old": pooled_78_old,
        "pooled_78_old_plus_1754": pooled_78_old_plus_1754,
        "pooled_78_old_plus_1754_plus_1755": pooled_78_all,
        "decomposition_78": dec78,
        "live_signatures_reverified": [
            {"stage": "fresh78_seed1755", "verified": ok}],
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
                "csidh_seasign_78bit_acceptance_probe_seed1755_" + n)
            for n in ("stage1_fresh78_seed1755.json",
                      "stage2_analysis.json")],
        "remaining_toy_simplifications": (
            "challenge space only 19^14 (~59.5 bits), still "
            "toy next to production SeaSign; two fresh secrets "
            "cannot prove a key effect absent in general, they "
            "only show whether these fresh keys read low or "
            "normal; class numbers and ideal orders are not "
            "re-derived here"),
    }


def demo() -> dict:
    """Short alias for the staged demo: loads the shipped
    staged JSONs, re-derives the acceptance rate, pooled
    tests and rejection decomposition, verifies the
    corrected challenge-digit range, and runs a small live
    set (re-verification of one staged signature, one live
    tamper check)."""
    return csidh_seasign_78bit_acceptance_probe_seed1755_demo()


if __name__ == "__main__":
    # Running the file directly (python3 <module>.py) needs
    # the repo root on sys.path for the package import.
    _repo_root = os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))))
    if _repo_root not in sys.path:
        sys.path.insert(0, _repo_root)
    _result = demo()
    print("SeaSign 78-bit acceptance probe, fresh secret "
          "(Round 178):")
    print(f"  expected acceptance: "
          f"{_result['expected_acceptance_rate']}")
    print(f"  fresh 78-bit seed 1755: "
          f"{_result['fresh78_acceptance_rate']} "
          f"over {_result['fresh78_total_trials']} trials")
    print(f"  digit range: {_result['fresh78_digit_min']}.."
          f"{_result['fresh78_digit_max']}, "
          f"-9 count {_result['fresh78_digit_minus9_count']}")
    print(f"  pooled 78-bit old+1754+1755: "
          f"z={_result['pooled_78_old_plus_1754_plus_1755']['z']}, "
          f"p={_result['pooled_78_old_plus_1754_plus_1755']['p_two_sided']}")
    print(f"  pooled 78-bit old+1754: "
          f"z={_result['pooled_78_old_plus_1754']['z']}, "
          f"p={_result['pooled_78_old_plus_1754']['p_two_sided']}")
    print(f"  pooled 78-bit old only: "
          f"z={_result['pooled_78_old']['z']}, "
          f"p={_result['pooled_78_old']['p_two_sided']}")
    print(f"  verdict: {_result['verdict']}")
    print(f"  live reverify: "
          f"{_result['live_signatures_reverified']}, tamper "
          f"rejected: {_result['live_tamper_message_rejected']}")
    print(f"  total seconds: {_result['total_seconds']}")
