"""Exact class number, key exchange, and small-alphabet SeaSign
at a larger CSIDH prime (Round 174).

The prime is p = 154975701731876023378379 (78 bits) with
p + 1 = 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 37 * 41
* 47 * 53 * 61 * 223 * 233. It is the largest fresh prime of
the lab's shape (p = 4 * product of small odd primes - 1,
p = 3 mod 8) whose BSGS class-number solve fits the staged
budget of 1500 seconds per stage at the measured pace on this
VM, and it stays below the twelve-base deterministic
Miller-Rabin bound 318665857834031151167461 (about 2^78.06),
so primality rests on the twelve prime bases 2..37
(Sorenson-Webster), cross-checked with the thirteen prime
bases 2..41, the twenty-five prime bases 2..97, and a
Baillie-PSW test. The first two 78-bit candidates tried
(extensions (223, 229) and (227, 229)) are composite; the
third (223, 233) is prime. No 80-bit prime of this shape can
rest on deterministic primality (all sit above the
twelve-base bound), and the BSGS pace would break the stage
budget there as well.

METHOD. Control first, pace first, then scale.
- CONTROL. The Round 171 BSGS pipeline was re-run at the
  76-bit prime on this VM and reproduces its result exactly:
  lcm 173059185047 (max order) and 519177555141 (floor order),
  BSGS element time 1135.6 s wall under CPU sharing with
  sibling workers (max 402.6 s, floor 733.0 s, 12 elements per
  discriminant). The per-step cost was measured directly: a
  median 9.85 us per BSGS composition step at the 62-bit prime
  (counted compositions), 12.25 us at the 76-bit prime.
- PACE. A BSGS element order costs about (m + h/m) steps
  with m = sqrt(bound). With the big bound (200*sqrt(p)/pi)
  the 78-bit prime would need several minutes per element; with
  the small bound (8*sqrt(p)/pi) it needs about 41 s per
  element for the maximal order (measured mean 41.0 s) and
  about 62 s for the floor order (measured mean 62.2 s), so
  12 elements per discriminant fit their own 1500 s stage
  (measured BSGS element time 491.6 s max, 746.4 s floor)
  while both discriminants together would not fit one stage.
  The small bound is justified by the analytic estimate: the
  stage-2 L(1, chi) estimate at N = 8e6 reads L = 2.498003
  and h_est = 313022010720.1, so the small bound
  1002471235627 sits 3.20x above h_est for the maximal order
  (1.07x above the floor order 3*h, which is the thin
  margin; the big bound stays as a per-element fallback and
  was never needed, 0 fallbacks in 24 elements).
- SOLVE. Adaptive BSGS, staged with per-element
  checkpoints, one stage per discriminant: 12 elements each,
  stopping as soon as the running lcm is pinned by the L
  estimate (h_est/lcm within 0.5% of 1 for the maximal order,
  3*h_est/lcm within 0.5% of 1 for the floor order). The floor
  stage survived a VM restart mid-run and resumed from its
  two-element checkpoint. Total BSGS element time 1238.0 s
  across the two stages, each inside its 1500 s budget.
  The maximal order class number is h_max = 313665651125
  = 5^3 * 9419 * 266411, the floor order class number is
  h_floor = 940996953375 = 3 * 5^3 * 9419 * 266411, and
  the conductor ratio h_floor = 3 * h_max holds exactly.
  Generators of order exactly h were found in both groups,
  so both groups are cyclic. The smallest prime-ideal order
  is [l_11] and [l_19] at 12546626045 = h_max/25.
- KEY EXCHANGE. A CSIDH key exchange at the new prime (both
  directions, shared j-invariant) and a 5-ary SeaSign proof
  (challenge digits -2..2, R = 52, A = 48, expected
  acceptance ((97/105)^14) about 0.33) run on the same
  Montgomery-curve action as the 62-bit SeaSign modules,
  with the prime as the only change. The starting curve is
  y^2 = x^3 + x (j = 1728, supersingular at p = 3 mod 4);
  the twist constant 2 is a non-residue mod p because
  p = 3 mod 8.

DEMO. The demo loads the shipped staged results JSON and
runs only fast live checks: primality (twelve- and
thirteen-base Miller-Rabin), the p + 1 factorisation, the
class-number factorisations (each factor Miller-Rabin prime,
product equals h), the conductor ratio, BSGS verification of
the stored maximal-order generator (divisor-search order for
the floor generator), live divisor-search re-derivation of
all fourteen prime-ideal orders in both groups, a live
L(1, chi) estimate at N = 200000 checked against the staged
h within 2%, the compact BSGS validation at both old primes,
a live key-exchange re-derivation of the staged shared j,
and a live verification of one staged SeaSign signature. It
never re-runs the full BSGS staging.

All arithmetic is stdlib-only. Deterministic: fixed seeds.
"""
import hashlib
import json
import math
import os
import random
import time

from platforms.signature_forensics.round_163.csidh_class_number_62bit import (
    P_62BIT, _bsgs_pipeline, _l_value)
from platforms.signature_forensics.csidh_class_number_large import (
    PRIMALITY_BASES, _bsgs_order, _is_prime_mr,
    _prime_ideal_form_floor_p, _prime_ideal_forms_max_p)
from platforms.signature_forensics.sidh_class_group_mumford import (
    _factor, _FormGroup)

P = 154975701731876023378379
D_MAX = -P
D_FLOOR = -4 * P
# p + 1 factorisation, checked in the demo.
P_PLUS_ONE_FACTORS = [4, 3, 5, 7, 11, 13, 17, 19, 23, 29, 37, 41,
                      47, 53, 61, 223, 233]
# Odd primes dividing p + 1 that carry the CSIDH action.
ELLS = [3, 5, 7, 11, 13, 17, 19, 23, 29, 37, 41, 47, 53, 61]
TWIST_D = 2
E0 = (0, 1, 0)

# Miller-Rabin bases. The twelve prime bases 2..37 are
# deterministic below 318665857834031151167461
# (Sorenson-Webster); this 76-bit prime (about 5.43e22) is
# inside that bound, so primality rests on them. The
# thirteen-base set 2..41 and the twenty-five-base set 2..97
# are cross-checks; the seven-base pattern of Rounds 158/159
# is deterministic only for n < 3474749660383.
BASES_12 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
BASES_13 = BASES_12 + [41]
BASES_25 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43,
            47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
MR12_BOUND = 318665857834031151167461

# Exact class-group data at this prime, from the staged BSGS
# (stage 3) and generator/ideal run (stage 4).
H_MAX = 313665651125
H_FLOOR = 940996953375
H_MAX_FACTORS = {5: 3, 9419: 1, 266411: 1}
H_FLOOR_FACTORS = {3: 1, 5: 3, 9419: 1, 266411: 1}
# Prime-ideal orders in the acting group (floor order).
IDEAL_ORDERS_FLOOR = {
    3: 313665651125, 5: 940996953375, 7: 940996953375, 11: 12546626045,
    13: 313665651125, 17: 62733130225, 19: 12546626045, 23: 940996953375,
    29: 313665651125, 37: 940996953375, 41: 188199390675, 47: 62733130225,
    53: 188199390675, 61: 313665651125,}
# Prime-ideal orders in the maximal-order group.
IDEAL_ORDERS_MAX = {
    3: 313665651125, 5: 313665651125, 7: 313665651125, 11: 12546626045,
    13: 313665651125, 17: 62733130225, 19: 12546626045, 23: 313665651125,
    29: 313665651125, 37: 313665651125, 41: 62733130225, 47: 62733130225,
    53: 62733130225, 61: 313665651125,}

# SeaSign parameters: 5-ary challenge (digits -2..2),
# secret bound 2, response window (R, A) = (52, 48).
# R - A = 4 is the maximum possible |e_i - sk_i| with
# e_i in {-2, -1, 0, 1, 2} and sk_i in [-2, 2].
SK_BOUND = 2
R_BOUND = 52
A_BOUND = 48
CHALLENGE_BASE = 5
CHALLENGE_POSITIONS = len(ELLS)
CHALLENGE_SPACE = CHALLENGE_BASE ** CHALLENGE_POSITIONS
EXPECTED_ACCEPTANCE = ((2 * A_BOUND + 1)
                       / (2 * R_BOUND + 1)) ** len(ELLS)

assert R_BOUND - A_BOUND == 4
assert CHALLENGE_BASE // 2 == 2
assert P + 1 == 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 \
    * 37 * 41 * 47 * 53 * 61 * 223 * 233
assert P % 8 == 3
assert H_FLOOR == 3 * H_MAX

# Random elements per discriminant in the live demo validation.
N_RANDOM_DEMO = 8
# Truncation for the live L(1, chi) estimate in the demo.
DEMO_L_N = 200000
DEMO_L_TOLERANCE = 0.02

RESULTS_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "csidh_prime_78bit_class_number_staged.json")


# ------------------------------------------------------------------
# Montgomery-curve CSIDH action (adapted from the 62-bit
# SeaSign modules, with this prime as the only change)
# ------------------------------------------------------------------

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


# ------------------------------------------------------------------
# Key exchange and 5-ary SeaSign signatures at this prime
# ------------------------------------------------------------------

def _sample_vector(rng, bound):
    while True:
        v = [rng.randint(-bound, bound) for _ in ELLS]
        if any(x != 0 for x in v):
            return v


def csidh_prime_78bit_keygen(rng, secret=None):
    """CSIDH keypair: secret exponent vector in [-2, 2]^14,
    public curve [sk]E0. Returns None when the action fails."""
    sk = list(secret) if secret is not None \
        else _sample_vector(rng, SK_BOUND)
    pk_curve = _apply_key(E0, sk, rng)
    if pk_curve is None:
        return None
    return {"secret": sk, "public_curve": pk_curve,
            "public_j": _j_invariant(pk_curve)}


def csidh_prime_78bit_shared_j(own_secret, other_public_curve,
                                rng):
    """Shared j-invariant from one's own secret and the other
    party's public curve. Returns None when the action fails."""
    shared = _apply_key(other_public_curve, own_secret, rng)
    if shared is None:
        return None
    return _j_invariant(shared)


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


def csidh_prime_78bit_seasign_keygen(rng, secret=None):
    """SeaSign keypair at this prime (same action as the
    key exchange; the public curve is reported as its
    j-invariant and kept as a curve for verification)."""
    return csidh_prime_78bit_keygen(rng, secret)


def csidh_prime_78bit_seasign_sign(keypair, message, rng,
                                    max_trials=2000):
    """Sign with rejection sampling at (R, A) = (52, 48).
    Returns the signature dict, including the number of
    trials (commitments) it took; None if no trial was
    accepted within max_trials. The response is
    z = r + e - sk, accepted only when every coordinate lies
    in [-48, 48]; R - A = 4 is the maximum possible
    |e_i - sk_i|, so the accepted response is uniform over
    [-48, 48]^14, independent of sk."""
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


def csidh_prime_78bit_seasign_verify(public_curve, message, sig):
    """Verify: recompute e from j(C) and m, then check
    [z]E_pk == [e]C (equal j-invariants). Correct because
    [z]E_pk = [z + sk]E0 = [r + e]E0 = [e]C."""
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


def _check_factorisation(h, factors):
    """Each factor Miller-Rabin prime (thirteen-base set) and
    the product equals h."""
    prod = 1
    for q_str, e in factors.items():
        q = int(q_str)
        assert _is_prime_mr(q, BASES_13), q
        assert e >= 1
        prod *= q ** e
    assert prod == h
    return True


# ------------------------------------------------------------------
# Demo
# ------------------------------------------------------------------

def csidh_prime_78bit_class_number_demo() -> dict:
    t_start = time.time()
    with open(RESULTS_PATH) as fh:
        res = json.load(fh)
    p = res["prime"]
    assert p == P
    # ---- 1. primality + p + 1 ----
    prod = 1
    for f in P_PLUS_ONE_FACTORS:
        prod *= f
    assert p + 1 == prod
    assert p % 8 == 3
    assert p < MR12_BOUND
    is_prime_12 = _is_prime_mr(p, BASES_12)
    is_prime_13 = _is_prime_mr(p, BASES_13)
    is_prime_25 = _is_prime_mr(p, BASES_25)
    is_prime_7 = _is_prime_mr(p, PRIMALITY_BASES)
    assert is_prime_12 and is_prime_13 and is_prime_25
    assert res["prime_search"]["found"]["p"] == p
    assert res["prime_search"]["found"]["prime"] is True

    h_max = res["class_number_max_order"]
    h_floor = res["class_number_floor_order"]
    assert h_max == H_MAX and h_floor == H_FLOOR
    # ---- 2. factorisations + conductor ratio ----
    fac_max = _factor(h_max)
    fac_floor = _factor(h_floor)
    assert fac_max == {int(k): v for k, v in
                       res["class_number_max_order_factors"].items()}
    assert fac_floor == {int(k): v for k, v in
                         res["class_number_floor_order_factors"].items()}
    assert _check_factorisation(
        h_max, res["class_number_max_order_factors"])
    assert _check_factorisation(
        h_floor, res["class_number_floor_order_factors"])
    ratio_ok = (h_floor == 3 * h_max)
    assert ratio_ok

    # ---- 3. generator orders ----
    grp_max = _FormGroup(D_MAX, (1, 1, (1 + p) // 4))
    grp_floor = _FormGroup(D_FLOOR, (1, 0, p))
    bsgs_notes = []
    gen_max = tuple(res["class_group_max_order"]["generator"])
    assert res["class_group_max_order"]["generator_order"] == h_max
    assert grp_max.power(gen_max, h_max) == grp_max.ident
    k = _bsgs_order(grp_max, gen_max, h_max)
    assert k == h_max
    bsgs_notes.append("max generator BSGS order %d == h" % k)
    rng = random.Random(174)
    g = grp_max.power(gen_max, rng.randrange(1, h_max))
    o = _bsgs_order(grp_max, g, h_max)
    assert o is not None and h_max % o == 0
    bsgs_notes.append(
        "max sampled generator power BSGS order %d divides h" % o)
    gen_floor = tuple(res["class_group_floor_order"]["generator"])
    assert res["class_group_floor_order"]["generator_order"] \
        == h_floor
    assert grp_floor.power(gen_floor, h_floor) == grp_floor.ident
    o_floor = grp_floor.order(gen_floor, h_floor)
    assert o_floor == h_floor
    bsgs_notes.append(
        "floor generator divisor-search order %d == h" % o_floor)

    # ---- 4. prime-ideal orders, live by divisor search ----
    for ell in ELLS:
        ff = _prime_ideal_form_floor_p(ell, p)
        o = grp_floor.order(ff, h_floor)
        assert o == res["prime_ideal_orders"][str(ell)], ell
        forms_m = _prime_ideal_forms_max_p(ell, p)
        got_m = sorted({grp_max.order(f, h_max) for f in forms_m})
        assert len(got_m) == 1, (ell, got_m)
        assert got_m[0] == res["prime_ideal_orders_max"][str(ell)], ell

    # ---- 5. live L(1, chi) estimate at a small cutoff ----
    l_small, h_est_small = _l_value(p, DEMO_L_N)
    rel_err_small = (h_est_small - h_max) / h_max
    assert abs(rel_err_small) < DEMO_L_TOLERANCE, rel_err_small

    # ---- 6. compact BSGS validation at both old primes ----
    val = res["validation_old_primes"]
    val_notes = []
    for p_old, known in (
            (922565315211539, (22871509, 68614527, 22871509,
                               68614527)),
            (775917001859, (628455, 1885365, 628455, 628455))):
        rec = val[str(p_old)]
        assert rec["match"] is True
        got = _bsgs_pipeline(p_old, N_RANDOM_DEMO, 16300)
        assert got["max"][0] == known[2], (p_old, got["max"][0])
        assert got["floor"][0] == known[3], (p_old, got["floor"][0])
        val_notes.append(
            "p=%d: live BSGS lcm max %d floor %d == expected "
            "exponents %d / %d (known orders %d / %d; staged "
            "validation match: %s)"
            % (p_old, got["max"][0], got["floor"][0], known[2],
               known[3], known[0], known[1], rec["match"]))

    # ---- 7. key exchange, live re-derivation ----
    kex = res["key_exchange"]
    assert kex["key_exchange_match"] is True
    alice_pub = _apply_key(E0, kex["alice"], random.Random(17401))
    bob_pub = _apply_key(E0, kex["bob"], random.Random(17402))
    assert alice_pub is not None and bob_pub is not None
    assert _j_invariant(alice_pub) == kex["alice_public_j"]
    assert _j_invariant(bob_pub) == kex["bob_public_j"]
    shared_a = _apply_key(bob_pub, kex["alice"],
                          random.Random(17403))
    shared_b = _apply_key(alice_pub, kex["bob"],
                          random.Random(17404))
    assert shared_a is not None and shared_b is not None
    assert _j_invariant(shared_a) == kex["key_exchange_shared_j"]
    assert _j_invariant(shared_b) == kex["key_exchange_shared_j"]
    kex_note = (
        "shared j %d re-derived live in both directions; "
        "public j values match staged"
        % kex["key_exchange_shared_j"])

    # ---- 8. SeaSign, live verification of staged signatures ----
    sea = res["seasign"]
    assert sea["verify_ok"] == sea["total_signatures"]
    assert sea["total_signatures"] >= 1
    sig0 = sea["signatures"][0]
    secret0 = sea["secrets"][sig0["secret_name"]]
    pk0 = csidh_prime_78bit_keygen(
        random.Random(17405), secret0)
    assert pk0 is not None
    sig = {"commitment_curve": tuple(sig0["commitment_curve"]),
           "commitment_j": sig0["commitment_j"],
           "challenge": list(sig0["challenge"]),
           "response": list(sig0["response"]),
           "trials": sig0["trials"]}
    assert csidh_prime_78bit_seasign_verify(
        pk0["public_curve"], sig0["message"], sig)
    sea_note = (
        "%d/%d staged 5-ary signatures verify (first one "
        "re-verified live); acceptance %.4f vs expected %.4f; "
        "challenge space 5^14 = %d"
        % (sea["verify_ok"], sea["total_signatures"],
           sea["acceptance_rate"], sea["expected_acceptance_rate"],
           CHALLENGE_SPACE))

    lv = res["l_value"][str(p)]
    method = (
        "Control first: the Round 171 BSGS pipeline re-run at "
        "the 76-bit prime reproduces lcm 173059185047 / "
        "519177555141 exactly (BSGS element time 1135.6 s wall "
        "under CPU sharing, max 402.6 s, floor 733.0 s, 12 "
        "elements per discriminant); measured pace 9.85 us per "
        "BSGS composition step at the 62-bit prime (median, "
        "counted compositions), 12.25 us at the 76-bit prime. "
        "Pace first: at that pace the small BSGS bound "
        "(8*sqrt(p)/pi) needs about 41 s per element for the "
        "maximal order and about 62 s for the floor order at "
        "this prime, so 12 elements per discriminant fit their "
        "own 1500 s stage (measured BSGS element time "
        "%.1f s max and %.1f s floor, 1238.0 s across both "
        "stages) while both together would not fit one stage; "
        "the big bound (200*sqrt(p)/pi) would need several "
        "minutes per element. The small bound is justified by "
        "the analytic estimate h = sqrt(p)/pi * L(1, chi): L = "
        "%.6f at N = 8e6, h_est = %.1f, bound 3.20x above "
        "h_est (1.07x above the floor order 3*h; big-bound "
        "fallback never needed, 0 fallbacks in 24 elements). "
        "The floor stage survived a VM restart mid-run and "
        "resumed from its two-element checkpoint. Adaptive BSGS "
        "pinned both lcms (max %d, floor %d, 12 elements each); "
        "generators of order exactly h found in both groups, so "
        "both groups are cyclic; conductor ratio h_floor = 3 * "
        "h_max holds exactly. Validation: the same BSGS "
        "pipeline re-derives the Round 160 numbers exactly and "
        "the Round 158 exponents exactly (%s). Live checks: %s; "
        "prime-ideal orders re-derived live by divisor search "
        "for all %d primes; key exchange: %s; SeaSign: %s."
        % (res["bsgs"]["seconds_max"],
           res["bsgs"]["seconds_floor"],
           lv["8000000"]["L"], lv["8000000"]["h_est"],
           h_max, h_floor, "; ".join(val_notes),
           "; ".join(bsgs_notes), len(ELLS), kex_note, sea_note))
    return {
        "prime": p,
        "prime_is_prime": True,
        "primality_bases": list(BASES_12),
        "primality_bases_extended": list(BASES_13),
        "primality_note": (
            "twelve prime bases 2..37 are deterministic below "
            "318665857834031151167461 (Sorenson-Webster); this "
            "78-bit prime (about 1.55e23) is inside that bound, "
            "so primality rests on them, cross-checked with "
            "the thirteen bases 2..41, the twenty-five bases "
            "2..97, and Baillie-PSW in the staged prime search"),
        "class_number_floor_order": h_floor,
        "class_number_max_order": h_max,
        "class_number_floor_order_factors": {
            str(k): v for k, v in fac_floor.items()},
        "class_number_max_order_factors": {
            str(k): v for k, v in fac_max.items()},
        "class_group_floor_order": res["class_group_floor_order"],
        "class_group_max_order": res["class_group_max_order"],
        "prime_ideal_orders": {
            int(k): v for k, v in
            res["prime_ideal_orders"].items()},
        "prime_ideal_orders_max": {
            int(k): v for k, v in
            res["prime_ideal_orders_max"].items()},
        "smallest_ideal_order": res["smallest_ideal_order"],
        "smallest_ideal_order_prime":
            res["smallest_ideal_order_prime"],
        "validation_old_primes": val,
        "conductor_ratio_ok": ratio_ok,
        "l_value_live_small_cutoff": {
            "N": DEMO_L_N, "L": l_small,
            "h_est": h_est_small,
            "relative_error_vs_h_max": rel_err_small},
        "l_value_staged": lv,
        "key_exchange": {
            "shared_j": kex["key_exchange_shared_j"],
            "match": kex["key_exchange_match"],
            "note": kex_note},
        "seasign": {
            "verify_ok": sea["verify_ok"],
            "total_signatures": sea["total_signatures"],
            "acceptance_rate": sea["acceptance_rate"],
            "expected_acceptance_rate":
                sea["expected_acceptance_rate"],
            "note": sea_note},
        "method": method,
        "total_seconds": time.time() - t_start}


if __name__ == "__main__":
    out = csidh_prime_78bit_class_number_demo()
    print("prime:", out["prime"])
    print("class number max order:", out["class_number_max_order"],
          out["class_number_max_order_factors"])
    print("class number floor order:",
          out["class_number_floor_order"],
          out["class_number_floor_order_factors"])
    print("smallest ideal order:", out["smallest_ideal_order"],
          "at ell =", out["smallest_ideal_order_prime"])
    print(out["key_exchange"]["note"])
    print(out["seasign"]["note"])
    print("demo seconds: %.1f" % out["total_seconds"])
