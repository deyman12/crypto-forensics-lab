"""SeaSign at a 5^14 challenge space and a fresh prime, R = 21 (Round 161).

This module scales the Round 159/160 SeaSign
(platforms/signature_forensics/csidh_seasign_larger.py and
csidh_seasign_raise_r.py) on the challenge axis again, this
time by adding two positions AND raising the randomness
bound together: the challenge is now a vector in
{-2, -1, 0, 1, 2}^14, i.e. 5^14 = 6,103,515,625 challenges
(~32.51 bits of entropy), 25x the 5^12 = 244,140,625 of
Rounds 159/160 and 625x the 5^10 = 9,765,625 of Round 158.
A forger guessing the challenge, or a rewinding argument
that must enumerate challenges, now faces 25x as many
possibilities as in Rounds 159/160, and the Fiat-Shamir
soundness error per round drops from 1/244140625 to
1/6103515625. (Still far from production SeaSign, which
targets ~128 bits of challenge entropy; see the
disclosures at the end of this docstring.)

Why 5^14, and the fresh prime. Fourteen challenge
positions need fourteen primes dividing p+1, i.e. a fresh
prime search plus a full CSIDH re-setup at a new prime -
exactly the work Round 159 did for twelve positions. The
search (stage 0, restart-safe, in the round workspace)
keeps the twelve Round 159/160 primes and tries pairs of
new primes in ascending-product order, so the smallest -
cheapest isogenies - prime wins: the first pair (53, 59)
gave a composite, the second pair (53, 61) gave the prime
p = 2982653664078908819 =
4*3*5*7*11*13*17*19*23*29*37*41*47*53*61 - 1 (62 bits,
3233x the Round 159 prime), found after 2 pairs in 0.0 s.
Primality is deterministic Miller-Rabin with the first
thirteen prime bases 2..41 (deterministic for
n < 3317044064679887385961981, which covers this prime);
the seven-base pattern of Rounds 158/159 is also run and
reported, but it is NOT the basis of the primality claim
here, because the 62-bit prime far exceeds its
deterministic bound 3474749660383. p = 3 mod 8 is
automatic - (p+1)/4 is a product of odd primes, hence
odd, so p+1 = 4 mod 8 - so 2 is a quadratic non-residue
mod p and the twist-by-2 machinery for the negative
direction works unchanged. The full ell-torsion is
Fp-rational for every ell in the set because every ell
divides p+1.

Class-number knowledge in the prime choice. Round 160
computed the exact class numbers at the old prime:
cl(O_K) = 22,871,509 = 797 x 28,697 cyclic, acting group
68,614,527 = 3 x 797 x 28,697 cyclic, with eleven of the
twelve prime ideals of full order and [l_7] of order
22,871,509 = h/3. That knowledge enters this prime choice
explicitly, as a stated selection criterion rather than a
re-verification: an exact reduced-form enumeration at
this 62-bit prime would cost hours (the Round 160 run
took ~27,500 chunk-seconds at 50 bits, and the b-loop
bound sqrt(p/3) grows from ~15.6M to ~31.5M), so the
criterion is checked against the class-number ESTIMATE
h ~= sqrt(p)/pi ~= 5.5 x 10^8 and the exact class number
and the fourteen ideal orders are NOT claimed here - they
are the explicit open follow-up, and no claim is made
that the fourteen ideals generate the class group. The
criterion has four parts:

- (a) p+1 = 4 x product of 14 distinct small odd primes,
  giving 14 challenge positions, with p = 3 mod 8.
- (b) Smallest such prime in ascending-product order
  (cheapest isogenies; slowest class-number growth).
- (c) Size relations against the estimated acting-group
  order h ~= 5.5 x 10^8: the accepted-response box
  (2A+1)^14 = 35^14 ~= 4.1 x 10^21 exceeds h by ~7.5 x 10^12,
  so the commitment heuristic (accepted randomness covers
  the class group many times over) holds with a far wider
  margin than at the old prime (19^12 ~= 2.2 x 10^15 vs
  h = 68,614,527, ratio ~3 x 10^7); and the challenge
  space 5^14 = 6,103,515,625 exceeds the estimated h by
  ~11x (was ~3.6x at the old prime), so the Fiat-Shamir
  challenge space is now an order of magnitude larger
  than the acting group itself.
- (d) Primality by the thirteen-base Miller-Rabin set
  (see above), with the seven-base set also reported.

The Round 160 lesson applied here is the [l_7]
deficiency: a prime ideal CAN have a deficient order
(h/3 at the old prime), so the module does not assume
the fourteen new ideals are all full-order - it states
the estimate-based criterion, discloses the missing
exact verification, and leaves it as the follow-up.

Rejection sampling, re-derived for 14 positions at
R = 21. The secret is sk in [-2, 2]^14, the randomness
is r in [-21, 21]^14, the challenge is e in
{-2, -1, 0, 1, 2}^14, and the response z = r + e - sk is
accepted only if every coordinate lies in [-17, 17]^14.
The widest possible shift is still |e_i - sk_i| <=
2 + 2 = 4, so the acceptance window keeps R - A = 4.
For every possible e and sk, the acceptance window is
fully inside the support of z_i = r_i + e_i - sk_i, so
conditional on acceptance each z_i is exactly uniform
over [-17, 17], independent of sk, e, and the other
coordinates. The acceptance probability is therefore
secret-independent and exactly ((2A + 1) / (2R + 1))^14
= (35/43)^14 ~= 0.0560, i.e. about 17.9 trials per
signature. Keeping R = 13 at 5^14 would give
(19/27)^14 ~= 0.0078, about 128 trials per signature, so
R = 21 buys ~7x acceptance at the larger challenge
space; the R = 21 rate at 5^14 (0.0560) is below the
Round 160 R = 21 rate at 5^12 (0.0846) only because the
challenge grew 25x, and it is still ~1.9x the Round 158
rate (19/27)^10 ~= 0.0298 at a 625x larger challenge
space. The price is the same as in Round 160: a wider
randomness support (43 values per coordinate) and a
wider accepted response range (35 values), so each trial
costs more group-action steps and each accepted response
carries more bits - but the uniformity argument is
unchanged, because it depends only on R - A = 4.

Measured costs at the new prime (before the staged run).
One _apply_key with a full R = 21 exponent vector over
14 positions takes ~0.38 s (was ~0.22 s over 12 positions
at R = 21 in Round 160), so a signature costs ~17.9 *
0.38 s ~= 6.8 s and the staged batch of 45 signatures
~5 minutes; verification takes ~0.30 s per signature,
and the 4-action key exchange ~0.11 s. The demo
therefore does NOT re-sign the whole batch: it loads the
staged artifacts (key exchange, before/after leak
statistics, 45 real signatures, synthetic after-statistics,
tamper results) and runs a small live set - one fresh keygen,
two fresh signatures with sign/verify, re-verification of
two staged signatures, and the four tamper tests live - in
well under 5 minutes.

The isogeny machinery is a self-contained copy of the
Round 159 helpers at the new prime (this module must not
monkey-patch the Round 159/160 globals); only the prime,
the fourteen primes, the challenge hash, and the
sign/verify wrappers are new here. The staged driver
lives in the Round 161 goal workspace
(seasign_larger/, NOT /tmp, which VM restarts clear);
each stage writes per-stage JSON plus a log recording
the stage command, seed, input size, and start time,
and stage 3 checkpoints after each secret so a restart
resumes from the last completed secret. The demo loads
the shipped staged artifacts and runs a small live set -
one fresh keygen, two fresh signatures with sign/verify,
re-verification of two staged signatures, and the four
tamper tests live.

Remaining toy simplifications, disclosed. The challenge
space is 5^14 = 6103515625 (~32.5 bits), still toy next
to the ~128-bit challenge entropy of production SeaSign,
and the secret/randomness bounds are small. The class
number and the ideal orders at the new prime are NOT
recomputed here (see the criterion above): the exact
acting-group order is estimated at ~= 5.5 x 10^8, not
proven, and no claim is made that the fourteen ideals
generate the class group. The commitment distribution
is uniform only up to the standard SeaSign heuristic:
given acceptance, r is uniform over a secret-shifted box
of 35^14 values, which is ~10^13 times the estimated
class number, so the induced distribution on commitment
curves is close to uniform, but exact uniformity is
proven here only for the response, which is what
rejection sampling controls. The challenge hash is plain
SHA-256 over "commitment_j|message", as in Rounds
155-160.
"""
import hashlib
import json
import math
import os
import random
import time

P = 2982653664078908819
ELLS = [3, 5, 7, 11, 13, 17, 19, 23, 29, 37, 41, 47, 53, 61]
TWIST_D = 2
E0 = (0, 1, 0)

SK_BOUND = 2
R_BOUND = 21
A_BOUND = 17
CHALLENGE_BASE = 5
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

# Round 159/160 prime and class numbers, for the
# comparison fields in the demo (no machinery is shared).
OLD_P = 922565315211539
OLD_H_MAX = 22871509
OLD_H_FLOOR = 68614527
OLD_CHALLENGE_SPACE = 244140625

# Sanity: the acceptance window must satisfy R - A = 4,
# the maximum possible |e_i - sk_i| with e_i in {-2..2}
# and sk_i in [-2, 2]; otherwise the accepted response
# would not be exactly uniform and secret-independent.
assert R_BOUND - A_BOUND == 4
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
    """Base-5 challenge: SHA-256 -> integer mod 5^14 ->
    14 base-5 digits mapped to {-2, -1, 0, 1, 2}."""
    digest = hashlib.sha256(
        f"{commitment_j}|{message}".encode()).digest()
    n = int.from_bytes(digest, "big") % CHALLENGE_SPACE
    e = []
    for _ in range(CHALLENGE_POSITIONS):
        e.append((n % CHALLENGE_BASE) - 2)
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
# 5^14 challenge space, R = 21.
#
# Secret key: exponent vector sk in [-SK_BOUND, SK_BOUND]^14.
# Public key: the curve E_pk = [sk]E0 (reported as its
# j-invariant; the curve itself is kept for verification).
# Sign(m): repeat sampling r in [-R_BOUND, R_BOUND]^14 and
#   commitment C = [r]E0, challenge e = H(j(C) || m) in
#   {-2, -1, 0, 1, 2}^14, response z = r + e - sk, until
#   every coordinate of z lies in [-A_BOUND, A_BOUND]; that
#   accepted signature is returned. The rejection window is
#   what makes the accepted response uniform over
#   [-A_BOUND, A_BOUND]^14, independent of sk (see the module
#   docstring for the exactness argument: R - A = 4 is the
#   maximum possible |e_i - sk_i|).
# Verify(pk, m, sig): recompute e from j(C) and m, then
#   check [z]E_pk == [e]C (equal j-invariants). Correct
#   because [z]E_pk = [z + sk]E0 = [r + e]E0 = [e]C.
# ----------------------------------------------------------------


def seasign_larger_challenge_keygen(rng, secret=None):
    sk = list(secret) if secret is not None \
        else _sample_vector(rng, SK_BOUND)
    pk_curve = _apply_key(E0, sk, rng)
    if pk_curve is None:
        return None
    return {"secret": sk, "public_curve": pk_curve,
            "public_j": _j_invariant(pk_curve)}


def seasign_larger_challenge_sign(keypair, message, rng,
                                  max_trials=2000):
    """Sign with rejection sampling at (R, A) = (21, 17).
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


def seasign_larger_challenge_sign_noreject(keypair, message, rng):
    """Round 155 replica at the 5-ary challenge (no
    rejection sampling), kept only as the leaky baseline
    for the before/after comparison: r in [-2, 2]^14,
    z = r + e - sk with e in {-2, -1, 0, 1, 2}^14,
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


def seasign_larger_challenge_verify(public_curve, message, sig):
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
        "csidh_seasign_larger_challenge_" + name)
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"staged artifact missing: {path} - run the staged "
            "driver in round161/seasign_larger/ first")
    with open(path) as f:
        return json.load(f)


def csidh_seasign_larger_challenge_demo() -> dict:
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

    # --- Load staged artifacts (stages 0-5). The heavy
    # work - 45 real signatures at ~18 trials each - was
    # done by the restart-safe staged driver; the demo
    # re-checks the staged numbers and runs a small live
    # set below.
    prime_search = _load_stage("prime_search.json")
    assert prime_search["found"]["p"] == P, \
        "staged prime must match this module"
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
    # summary fields).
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
    rng_live = random.Random(1619)
    live_kp = seasign_larger_challenge_keygen(
        rng_live, secret=secrets["mixed"])
    assert live_kp is not None, "live keygen must succeed"
    live_sigs = []
    live_sign_times = []
    live_verify_times = []
    live_verify_ok = 0
    for i in range(2):
        message = f"seasign larger challenge round 161 live mixed {i}"
        ts = time.time()
        sig = seasign_larger_challenge_sign(live_kp, message, rng_live)
        live_sign_times.append(time.time() - ts)
        assert sig is not None, "live sign must succeed"
        tv = time.time()
        ok = seasign_larger_challenge_verify(live_kp["public_curve"],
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
        ok = seasign_larger_challenge_verify(
            pk_curve,
            f"seasign larger challenge round 161 {name} 0", sig)
        assert ok, f"staged signature {name} 0 must verify live"
        staged_reverify.append({"secret": name, "verified": ok})
    t_reverify = time.time()

    # --- Tamper tests, live, on the first staged
    # signature (all_minus2 0): modified message, modified
    # response (still inside [-17, 17]), modified challenge,
    # wrong public key. All four must be rejected.
    first_entry = sigs_stage["signatures"]["all_minus2"][0]
    first_sig = _sig_from_json(first_entry)
    first_pk = tuple(
        sigs_stage["public_curves"]["all_minus2"])
    message0 = "seasign larger challenge round 161 all_minus2 0"
    tamper_message = seasign_larger_challenge_verify(
        first_pk, message0 + " (forged)", first_sig)
    tampered = dict(first_sig)
    tampered["response"] = list(first_sig["response"])
    idx = next(i for i, v in enumerate(tampered["response"])
               if v < A_BOUND)
    tampered["response"][idx] += 1
    tamper_response = seasign_larger_challenge_verify(
        first_pk, message0, tampered)
    tampered_ch = dict(first_sig)
    tampered_ch["challenge"] = list(first_sig["challenge"])
    v0 = tampered_ch["challenge"][0]
    tampered_ch["challenge"][0] = -2 if v0 == 2 else v0 + 1
    tamper_challenge = seasign_larger_challenge_verify(
        first_pk, message0, tampered_ch)
    other = seasign_larger_challenge_keygen(rng_live)
    assert other is not None, "tamper keygen must succeed"
    tamper_pubkey = seasign_larger_challenge_verify(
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
    assert tv_before > 0.4, "before: secrets far apart"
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
        assert abs(after_stats[name]["mean"]) < 1.5
        assert abs(after_synth_stats[name]["mean"]) < 0.1
        assert after_synth_stats[name]["chi2_vs_uniform"] < 80
    assert tv_after_synth < 0.05, \
        "after: secrets indistinguishable"
    mean_gap_after_synth = round(
        after_synth_stats["all_minus2"]["mean"]
        - after_synth_stats["all_plus2"]["mean"], 4)
    assert abs(mean_gap_after_synth) < 0.1
    mean_gap_after = round(
        after_stats["all_minus2"]["mean"]
        - after_stats["all_plus2"]["mean"], 4)

    est_h = round(math.isqrt(P) / math.pi)
    trade_off = (
        "Raising the challenge to 5^14 at a fresh prime with "
        "R = 21 keeps acceptance usable while multiplying the "
        "challenge space 25x over Rounds 159/160. Measured "
        f"acceptance is {acceptance_rate} (expected "
        f"{round(EXPECTED_ACCEPTANCE, 4)}, ~{round(1 / EXPECTED_ACCEPTANCE, 1)} "
        "trials per signature), "
        f"{round(acceptance_rate / 0.0795, 2)}x the Round 160 "
        "R = 21 rate 0.0795 at 5^12 and "
        f"{round(acceptance_rate / 0.0298, 2)}x the Round 158 "
        "rate 0.0298 at 5^10 - so acceptance stays above the "
        "Round 158 level even though the challenge space is "
        "625x larger than Round 158's. The synthetic "
        "total-variation distance between the two extreme "
        "secrets is "
        f"{tv_after_synth} (was {tv_before} before rejection "
        "sampling), so the leak stays closed: the uniformity "
        "argument depends only on R - A = 4, which holds at "
        "the new (R, A) = (21, 17). Verification is "
        "unaffected - 45/45 staged signatures verify, the "
        "live signatures verify, and all four tamper tests "
        "reject. The cost is a wider randomness support and "
        "a wider accepted response range (35 values, vs 19 "
        "at R = 13 in Round 159 and 35 at R = 21 in Round "
        "160), plus two extra isogeny positions per group "
        "action (53 and 61 are the most expensive primes in "
        "the set); the trial-count saving dominates, so mean "
        "signing time per signature stays minutes-scale for "
        "the whole staged batch. The prime choice follows "
        "the class-number criterion in the module docstring "
        "(smallest p+1 with 14 small prime factors; "
        "estimated acting-group order ~5.5 x 10^8, challenge "
        "space ~11x that estimate, response box ~7.5 x 10^12x); "
        "the exact class number and the fourteen ideal "
        "orders at the new prime are NOT verified here and "
        "remain the open follow-up.")

    return {
        "scheme": (
            "SeaSign-style Fiat-Shamir over the CSIDH "
            "class-group action with rejection sampling at "
            "a fresh prime (SHA-256 challenge in "
            "{-2,-1,0,1,2}^14, response z = r + e - sk, "
            "verify [z]E_pk == [e]C) - Round 161 scales the "
            "challenge to 5^14 at R = 21"),
        "prime": P,
        "prime_factorisation": (
            "p + 1 = 4*3*5*7*11*13*17*19*23*29*37*41*47*53*61"),
        "prime_search": {
            "pairs_tried": prime_search["pairs_tried"],
            "new_primes": [53, 61],
            "first_pair_composite": prime_search["tried"][0],
            "time_box_seconds": prime_search["time_box_seconds"],
            "search_seconds": prime_search["elapsed_seconds"],
            "search_reason": (
                "fresh prime search: 14 challenge positions "
                "need 14 primes dividing p+1; the twelve "
                "Round 159/160 primes are kept and two new "
                "primes are added, tried in ascending-product "
                "order so the smallest (cheapest isogenies) "
                "prime wins"),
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
        "prime_growth_vs_round_159": round(P / OLD_P, 1),
        "base_curve": "y^2 = x^3 + x",
        "base_j": base_j,
        "class_number": None,
        "class_number_estimate": est_h,
        "class_number_estimate_note": (
            "h ~= sqrt(p)/pi ~= 549,732,662 for the acting "
            "group (discriminant -4p); the exact class "
            "numbers at this 62-bit prime are NOT computed "
            "here - the Round 160 enumeration took ~27,500 "
            "chunk-seconds at 50 bits and the b-loop bound "
            "sqrt(p/3) grows to ~31.5M here, so exact "
            "numbers and the fourteen prime-ideal orders "
            "are the open follow-up, not a claim of this "
            "module"),
        "class_number_criterion": {
            "old_prime": OLD_P,
            "old_class_number_max_order": OLD_H_MAX,
            "old_class_number_floor_order": OLD_H_FLOOR,
            "old_prime_ideal_orders_note": (
                "at the old prime eleven of twelve prime "
                "ideals had full order 68,614,527 and [l_7] "
                "had order 22,871,509 = h/3; a prime ideal "
                "can therefore be deficient, so this module "
                "does not assume the fourteen new ideals are "
                "all full-order"),
            "estimated_class_number": est_h,
            "challenge_space_vs_estimated_class_number": round(
                CHALLENGE_SPACE / est_h, 1),
            "response_box_vs_estimated_class_number": round(
                (2 * A_BOUND + 1) ** CHALLENGE_POSITIONS / est_h, 1),
            "criterion": (
                "(a) p+1 = 4 x product of 14 distinct small "
                "odd primes, p = 3 mod 8; (b) smallest such "
                "prime in ascending-product order; (c) "
                "estimated acting-group order h ~= sqrt(p)/pi "
                "must satisfy (2A+1)^14 >> h (commitment "
                "heuristic) and 5^14 > h (challenge space "
                "larger than the acting group); (d) primality "
                "by the thirteen-base Miller-Rabin set"),
        },
        "key_exchange_shared_j": jAB,
        "key_exchange_match": kex["key_exchange_match"],
        "key_exchange_seconds_staged": kex["elapsed_seconds"],
        "secret_bound": SK_BOUND,
        "randomness_bound": R_BOUND,
        "acceptance_bound": A_BOUND,
        "rejection_criterion": (
            "accept iff every coordinate of z = r + e - sk "
            "lies in [-17, 17]; R - A = 4 is the maximum "
            "possible |e_i - sk_i| with e_i in {-2..2} and "
            "sk_i in [-2, 2], so the accepted response is "
            "exactly uniform over [-17, 17]^14, independent "
            "of the secret key"),
        "challenge_space": CHALLENGE_SPACE,
        "challenge_space_description": "{-2,-1,0,1,2}^14 (5^14)",
        "challenge_space_bits": round(
            math.log2(CHALLENGE_SPACE), 2),
        "challenge_space_growth_vs_round_159": round(
            CHALLENGE_SPACE / OLD_CHALLENGE_SPACE, 1),
        "challenge_space_growth_vs_round_158": round(
            CHALLENGE_SPACE / 9765625, 1),
        "challenge_base": CHALLENGE_BASE,
        "challenge_positions": CHALLENGE_POSITIONS,
        "expected_acceptance_rate": round(EXPECTED_ACCEPTANCE, 4),
        "expected_acceptance_formula": "(35/43)^14",
        "expected_trials_per_signature": round(
            1 / EXPECTED_ACCEPTANCE, 2),
        "signatures_per_secret": sigs_stage["signatures_per_secret"],
        "total_signatures": sigs_stage["total_signatures"],
        "total_trials": sigs_stage["total_trials"],
        "acceptance_rate": acceptance_rate,
        "acceptance_vs_round_160_r21": round(
            acceptance_rate / 0.0795, 2),
        "acceptance_vs_round_158": round(
            acceptance_rate / 0.0298, 2),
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
            "two extreme secrets); supports nearly disjoint "
            "([-2,6] for sk=-2 vs [-6,2] for sk=+2); "
            "P(z=6|sk=-2)=1/25, P(z=6|sk=+2)=0"),
        "before_real_signatures_per_secret":
            before["before_real_signatures_per_secret"],
        "before_real_response_stats": before["before_real"],
        "before_synthetic_seconds_staged": before["elapsed_seconds"],
        "after_response_stats_real": after_stats,
        "after_mean_gap_minus2_vs_plus2_real": mean_gap_after,
        "after_total_variation_minus2_vs_plus2": tv_after_real,
        "after_total_variation_real_note": (
            "real signatures only: 210 response coordinates "
            "per secret over 35 bins, so this TV is "
            "noise-dominated (expected ~0.17 for two "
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
            "accepted response uniform over [-17, 17]^14 for "
            "every secret: per-secret means ~0, ranges "
            "coincide at [-17, 17], chi-square consistent "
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
        "load_staged_seconds": round(t_load - t_setup, 3),
        "recheck_staged_seconds": round(t_recheck - t_load, 3),
        "live_sign_seconds_total": round(t_live_sign - t_recheck, 3),
        "live_reverify_seconds": round(t_reverify - t_live_sign, 3),
        "live_tamper_seconds": round(t_tamper - t_reverify, 3),
        "total_seconds": round(time.time() - t0, 1),
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "csidh_seasign_larger_challenge_" + n) for n in
            ("prime_search.json", "stage1_kex.json",
             "stage2_before.json", "stage3_signatures.json",
             "stage4_after_synth.json", "stage5_tamper.json")],
        "remaining_toy_simplifications": (
            "challenge space only 5^14 = 6103515625 (~32.5 "
            "bits), still toy next to production SeaSign's "
            "~128 bits; small secret / randomness bounds; "
            "class number and ideal orders at the new prime "
            "NOT verified (estimated h ~= 5.5 x 10^8 only), "
            "so no claim that the fourteen ideals generate "
            "the class group; commitment distribution uniform "
            "only up to the SeaSign heuristic (accepted r "
            "uniform over a secret-shifted box of 35^14 "
            "values) - exact uniformity is proven here only "
            "for the response; raising the challenge to 5^14 "
            "at fixed R would drop acceptance to ~0.008, so "
            "R = 21 is what keeps it usable"),
    }
