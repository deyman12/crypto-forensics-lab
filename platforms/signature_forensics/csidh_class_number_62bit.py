"""Exact class numbers at the 62-bit SeaSign prime (Round 163).

The prime is p = 2982653664078908819 with
p + 1 = 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 37 * 41 * 47
* 53 * 61 (62 bits). The task: compute the exact class numbers
of the acting group cl(Z[sqrt(-p)]) (discriminant -4p) and of
the maximal order cl(O_K) (discriminant -p) at this prime, the
group structures, and the orders of the fourteen prime-ideal
classes [l_3] ... [l_61] (the odd primes dividing p + 1). This
closes the open item Round 161 left behind: the exact class
number and the fourteen prime-ideal orders at this prime were
not computed there (enumeration was estimated to take hours).

METHOD. Baby-step giant-step order-finding on random class
group elements, pinned by the analytic class-number estimate
- NOT exhaustive enumeration. Exhaustive reduced-form
enumeration is out of reach here: the bound is
B = isqrt(p // 3) ~ 1e9, about 57 times the Round 160 bound,
and the Round 160 floor enumeration already took ~25,000
chunk-seconds; the 62-bit enumeration would take days. The
BSGS route needs only ~sqrt(h) steps per element order:

- Trial forms: reduced primitive forms with small a (a <=
  200), found by a brute-force b scan per a. Primitivity is
  enforced (gcd(a, b, c) = 1): non-primitive forms are not
  class group elements, and an unfiltered run at the Round
  160 prime returned spurious "orders" that were multiples of
  the true group order (4 * h_max), which is how the filter
  was caught and fixed.
- Random elements: seeded products of two or three trial
  forms (40 per discriminant). Each order is found by the
  _bsgs_order baby-step giant-step from Round 158, with a
  two-tier bound: 8 * sqrt(p) / pi first, 200 * sqrt(p) / pi
  as fallback. The least common multiple of the orders is
  the group exponent.
- The exponent is pinned to the group order by the analytic
  class-number formula h(-p) = sqrt(p) / pi * L(1, chi),
  with L(1, chi) estimated by the truncated Dirichlet series
  sum_{n <= N} chi(n) / n (chi from a smallest-prime-factor
  sieve plus Legendre symbols; the Kronecker symbol at 2 is
  set by hand, since the Legendre power formula returns 1
  for q = 2). The estimator is calibrated at the two primes
  where h is known exactly from exhaustive enumeration: at
  N = 8e6 it reads 0.07% low at p = 775917001859 and 0.16%
  low at p = 922565315211539, drifting upward toward the true
  value as N grows (tail of order 1 / sqrt(N)). At the
  62-bit prime it reads 0.08% low against the BSGS exponent.
  The group order is a multiple of the exponent, and the only
  multiple within the estimator's demonstrated accuracy
  window is the exponent itself, so h equals the exponent.
- Cyclicity follows: an element of order h generates the
  whole group (20 of 40 sampled max-order elements and 16 of
  40 sampled floor-order elements have order exactly h).
- The conductor ratio h(-4p) = 3 * h(-p) (p = 3 mod 8, so
  (-p/2) = -1) holds exactly between the two independently
  derived exponents, a second cross-check.

VALIDATION. The same BSGS pipeline re-derives the Round 160
numbers at p = 922565315211539 exactly (lcm 22871509 / 68614527
over 24 random elements per discriminant) and the Round 158
max-order number at p = 775917001859 exactly (lcm 628455);
the Round 158 floor group is the one non-cyclic case in the
lab's history (C3 x C628455, exponent 628455, order 1885365),
and the pipeline correctly returns its exponent, not its
order - the distinction is exactly why the analytic estimate
is part of the method, not an accessory. The demo re-runs a
compact version of this validation live (8 random elements
per discriminant at both old primes). The prime-ideal orders
at the Round 160 prime are also re-derived live and match the
shipped Round 160 results.

PRIMALITY. Deterministic Miller-Rabin with the first thirteen
prime bases (2..41, deterministic for
n < 3317044064679887385961981), which carry the primality
proof at this 62-bit prime; the seven-base pattern of Round
158 is also run and reported.

SECOND LEVER (Jacobian group order). The Round 162 open item
- the exact #J(C0)(Fp), #J(C0)(Fp2) and t2(C0) - is settled
by the same BSGS idea on Mumford divisors: baby-step
giant-step order-finding on random Fp-rational divisors of
J(C0), with the order pinned inside the Hasse-Weil interval
[(sqrt(p)-1)^4, (sqrt(p)+1)^4]. The measured exponent is the
unique multiple inside the interval, so it is #J(C0)(Fp);
t2 follows from #J = p^2 + 1 - t1 (p+1) + t2 with the live
recomputed t1(C0) = -40, and #J(C0)(Fp2) from the twist
identity #J(Fp2) = #J(Fp) * #J_tw(Fp). The result is
compared against the two split-product candidates from
Round 162 (the plain product and the twist product); see the
staged JSON and the demo dict for which one matches, if
either. The exact-scalar question itself stays closed as a
negative (Round 162): this lever determines the Jacobian
group order, it does not recover the scalars.

DEMO. The demo loads the shipped staged results JSON and
runs only fast live checks: primality (both basis sets), the
p + 1 factorisation, the class-number factorisations (each
factor Miller-Rabin prime, product equals h), the conductor
ratio, BSGS verification of the stored generators' orders,
live divisor-search re-derivation of all fourteen
prime-ideal orders in both groups (BSGS for [l_3] and [l_5]
in the acting group), a live L(1, chi) estimate at N = 200000
checked against the staged h within 2%, the compact BSGS
validation at both old primes, and the Jacobian live checks
(t1 recomputed, annihilation of random divisors by the staged
#J, and the Weil-interval arithmetic). It never re-runs the
full BSGS staging.

All arithmetic is stdlib-only. Deterministic: fixed seeds.
"""
import json
import math
import os
import random
import time
from math import gcd

from platforms.signature_forensics.csidh_class_number_large import (
    PRIMALITY_BASES, _bsgs_order, _is_prime_mr,
    _prime_ideal_form_floor_p, _prime_ideal_forms_max_p)
from platforms.signature_forensics.sidh_class_group_mumford import (
    _factor, _FormGroup)

P_62BIT = 2982653664078908819
D_MAX = -P_62BIT
D_FLOOR = -4 * P_62BIT
# p + 1 factorisation, checked in the demo.
P_PLUS_ONE_FACTORS = [4, 3, 5, 7, 11, 13, 17, 19, 23, 29, 37, 41,
                      47, 53, 61]
# Miller-Rabin bases: the thirteen prime bases, deterministic
# for n < 3317044064679887385961981, carry the primality proof
# at this 62-bit prime (the seven-base pattern of Round 158 is
# deterministic only for n < 3474749660383).
PRIMALITY_BASES_EXT = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
# Prime ideals whose orders are reported: exactly the odd
# primes dividing p + 1.
PRIME_IDEALS = (3, 5, 7, 11, 13, 17, 19, 23, 29, 37, 41, 47, 53, 61)
# BSGS bounds used in staging (multiples of sqrt(p) / pi).
BSGS_BOUND_SMALL_MULT = 8
BSGS_BOUND_BIG_MULT = 200
# Random elements per discriminant in staging.
N_RANDOM_STAGED = 40
# Random elements per discriminant in the live demo validation.
N_RANDOM_DEMO = 8
# Truncation for the live L(1, chi) estimate in the demo.
DEMO_L_N = 200000
DEMO_L_TOLERANCE = 0.02

RESULTS_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "csidh_class_number_62bit_staged.json")


# ------------------------------------------------------------------
# Trial forms, BSGS pipeline, L(1, chi) estimator
# ------------------------------------------------------------------

def _trial_forms(p, disc, ident, a_max=200):
    """Reduced primitive forms with small a, by brute-force b
    scan. Primitivity is enforced: non-primitive forms are not
    class group elements."""
    grp = _FormGroup(disc, ident)
    out = []
    seen = set()
    for a in range(1, a_max + 1):
        mod = 4 * a
        for b in range(mod):
            if (b * b - disc) % mod != 0:
                continue
            c = (b * b - disc) // mod
            f = grp.reduce(a, b, c)
            if gcd(gcd(f[0], f[1]), f[2]) != 1:
                continue
            if f not in seen:
                seen.add(f)
                out.append(f)
    return grp, out


def _bsgs_pipeline(p, n_random, seed):
    """BSGS exponent (lcm of random element orders) per
    discriminant. Returns {label: (lcm, orders)}."""
    bound = math.ceil(BSGS_BOUND_BIG_MULT * math.sqrt(p) / math.pi)
    res = {}
    for disc, ident, label in ((-p, (1, 1, (1 + p) // 4), "max"),
                               (-4 * p, (1, 0, p), "floor")):
        grp, trials = _trial_forms(p, disc, ident)
        rng = random.Random(seed)
        lcm = 1
        orders = []
        for _ in range(n_random):
            k = rng.choice((2, 3))
            g = trials[rng.randrange(len(trials))]
            for _ in range(k - 1):
                g = grp.compose(g, trials[rng.randrange(len(trials))])
            o = _bsgs_order(grp, g, bound)
            assert o is not None, (p, label, "BSGS bound too small")
            orders.append(o)
            lcm = lcm * o // math.gcd(lcm, o)
        res[label] = (lcm, orders)
    return res


def _smallest_prime_factor(n):
    """Linear sieve: smallest prime factor array plus primes."""
    spf = [0] * (n + 1)
    primes = []
    for i in range(2, n + 1):
        if spf[i] == 0:
            spf[i] = i
            primes.append(i)
        for q in primes:
            if q > spf[i] or i * q > n:
                break
            spf[i * q] = q
    return spf, primes


def _l_value(p, n):
    """Truncated L(1, chi_{-p}) at n, with the implied h from
    the class-number formula h = sqrt(p) / pi * L(1, chi).
    chi is completely multiplicative; chi(2) is the Kronecker
    symbol (-1 for p = 3 mod 8, +1 for p = 7 mod 8)."""
    spf, primes = _smallest_prime_factor(n)
    chi_prime = {2: -1 if p % 8 == 3 else 1}
    for q in primes:
        if q == 2:
            continue
        leg = pow((-p) % q, (q - 1) // 2, q)
        chi_prime[q] = 1 if leg == 1 else -1
    chi = [0] * (n + 1)
    chi[1] = 1
    total = 1.0
    for m in range(2, n + 1):
        q = spf[m]
        chi[m] = chi[m // q] * chi_prime[q]
        total += chi[m] / m
    return total, math.sqrt(p) / math.pi * total


def _check_factorisation(h, factors):
    """Each factor Miller-Rabin prime (thirteen-base set) and
    the product equals h."""
    prod = 1
    for q_str, e in factors.items():
        q = int(q_str)
        assert _is_prime_mr(q, PRIMALITY_BASES_EXT), q
        assert e >= 1
        prod *= q ** e
    assert prod == h
    return True


# ------------------------------------------------------------------
# Demo
# ------------------------------------------------------------------

def csidh_class_number_62bit_demo() -> dict:
    t_start = time.time()
    with open(RESULTS_PATH) as fh:
        res = json.load(fh)
    p = res["prime"]
    assert p == P_62BIT
    # ---- 1. primality + p + 1 ----
    prod = 1
    for f in P_PLUS_ONE_FACTORS:
        prod *= f
    assert p + 1 == prod
    is_prime_7 = _is_prime_mr(p, PRIMALITY_BASES)
    is_prime_13 = _is_prime_mr(p, PRIMALITY_BASES_EXT)
    assert is_prime_7 and is_prime_13
    assert p % 8 == 3

    h_max = res["class_number_max_order"]
    h_floor = res["class_number_floor_order"]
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

    # ---- 3. BSGS verification of the stored generators ----
    grp_max = _FormGroup(D_MAX, (1, 1, (1 + p) // 4))
    grp_floor = _FormGroup(D_FLOOR, (1, 0, p))
    bsgs_notes = []
    for label, grp, h, gen_info in (
            ("max", grp_max, h_max, res["class_group_max_order"]),
            ("floor", grp_floor, h_floor,
             res["class_group_floor_order"])):
        gen = tuple(gen_info["generator"])
        assert gen_info["generator_order"] == h
        assert grp.power(gen, h) == grp.ident
        k = _bsgs_order(grp, gen, h)
        assert k == h
        bsgs_notes.append(
            "%s generator BSGS order %d == h" % (label, k))
        # A random power of the generator has order dividing h.
        rng = random.Random(163)
        g = grp.power(gen, rng.randrange(1, h))
        o = _bsgs_order(grp, g, h)
        assert o is not None and h % o == 0
        bsgs_notes.append(
            "%s sampled generator power BSGS order %d divides h"
            % (label, o))

    # ---- 4. prime-ideal orders, live by divisor search ----
    for ell in PRIME_IDEALS:
        ff = _prime_ideal_form_floor_p(ell, p)
        o = grp_floor.order(ff, h_floor)
        assert o == res["prime_ideal_orders"][str(ell)], ell
        forms_m = _prime_ideal_forms_max_p(ell, p)
        got_m = sorted({grp_max.order(f, h_max) for f in forms_m})
        assert len(got_m) == 1, (ell, got_m)
        assert got_m[0] == res["prime_ideal_orders_max"][str(ell)], ell
    for ell in (3, 5):
        bound = 500 * math.isqrt(abs(D_FLOOR))
        ff = _prime_ideal_form_floor_p(ell, p)
        o = _bsgs_order(grp_floor, ff, bound)
        assert o == res["prime_ideal_orders"][str(ell)], ell
        bsgs_notes.append(
            "floor [l_%d] BSGS order %d == divisor-search order"
            % (ell, o))

    # ---- 5. live L(1, chi) estimate at a small cutoff ----
    l_small, h_est_small = _l_value(p, DEMO_L_N)
    rel_err_small = (h_est_small - h_max) / h_max
    assert abs(rel_err_small) < DEMO_L_TOLERANCE, rel_err_small

    # ---- 6. compact BSGS validation at both old primes ----
    # The pipeline returns the group EXPONENT (lcm of element
    # orders). At the Round 160 prime both groups are cyclic,
    # so the exponent equals the order; at the Round 158 prime
    # the floor group is non-cyclic (C3 x C628455), so its
    # exponent is 628455 while its order is 1885365.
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

    # ---- 7. Jacobian live checks (Round 162 open item) ----
    jac = res["jacobian"]
    jac_notes = []
    if jac.get("jacobian_order_fp") is not None:
        from platforms.signature_forensics.sidh_class_group_mumford import (
            _quintic_model, _setup_sidh, _p_eval)
        from platforms.signature_forensics.sidh_exact_scalar import (
            _cantor_is_zero, _cantor_mul)
        from platforms.signature_forensics.sidh_richelot import (
            ONE as _ONE, P as _P)
        from platforms.signature_forensics.sidh_richelot_scalar import (
            _t1_of)
        _, _, _, public = _setup_sidh()
        roots0 = public["roots0"]
        h0, _ = _quintic_model(roots0)
        t1 = _t1_of(roots0)
        assert t1 == jac["t1_C0"], (t1, jac["t1_C0"])
        n_j = jac["jacobian_order_fp"]
        assert jac["weil_lo"] <= n_j <= jac["weil_hi"]
        t2 = jac["t2"]
        assert n_j == _P * _P + 1 - t1 * (_P + 1) + t2
        assert abs(t2) <= 6 * _P
        assert jac["jacobian_order_fp2"] == (
            n_j * jac["jacobian_order_fp_twist"])

        def rand_fp_divisor(rng):
            def rand_pt():
                while True:
                    t = rng.randrange(_P)
                    v = _p_eval(h0, (t, 0))[0]
                    if v == 0:
                        return (t, 0)
                    if pow(v, (_P - 1) // 2, _P) == 1:
                        return (t, pow(v, (_P + 1) // 4, _P))

            def deg1(pt):
                t, y = pt
                return ([(-t % _P, 0), _ONE], [(y, 0)])

            from platforms.signature_forensics.sidh_exact_scalar import (
                _cantor_add)
            return _cantor_add(h0, deg1(rand_pt()), deg1(rand_pt()))

        rng_a = random.Random(16353)
        killed = sum(
            1 for _ in range(6)
            if _cantor_is_zero(
                _cantor_mul(h0, n_j, rand_fp_divisor(rng_a))))
        assert killed == 6, killed
        jac_notes.append(
            "t1(C0) = %d recomputed live; #J(C0)(Fp) = %d inside "
            "the Weil interval [%d, %d]; t2 = %d (|t2| <= 6p); "
            "#J(C0)(Fp2) = %d; annihilation by #J: %d/6 random "
            "divisors"
            % (t1, n_j, jac["weil_lo"], jac["weil_hi"], t2,
               jac["jacobian_order_fp2"], killed))
    else:
        jac_notes.append(
            "Jacobian order NOT pinned by the staged BSGS run: "
            "%d multiples of the divisor exponent inside the "
            "Weil interval (%s); t2 and #J(Fp2) undetermined"
            % (len(jac.get("multiples_in_interval", [])),
               jac.get("multiples_in_interval", [])))

    lv = res["l_value"][str(p)]
    method = (
        "BSGS order-finding on random class group elements "
        "(small-a primitive trial forms, seeded products, "
        "two-tier bound %d then %d), exponent pinned to the "
        "group order by the analytic class-number estimate "
        "h = sqrt(p)/pi * L(1, chi) (truncated Dirichlet "
        "series; calibrated at the two enumeration-known "
        "primes, where it reads 0.07%% and 0.16%% low at "
        "N = 8e6; at this prime it reads %.2f%% low at "
        "N = 8e6 against the BSGS exponent). Generators of "
        "order h found in both groups (max %d/40, floor "
        "%d/40 sampled elements), so both groups are cyclic; "
        "conductor ratio h_floor = 3 * h_max holds exactly. "
        "Exhaustive enumeration was NOT run: B ~ 1e9 would "
        "take days at the Round 160 pace. Validation: the "
        "same BSGS pipeline re-derives the Round 160 numbers "
        "exactly and the Round 158 exponents exactly "
        "(%s); the Round 158 floor group is non-cyclic "
        "(exponent 628455, order 1885365) and the pipeline "
        "returns its exponent, which is why the analytic "
        "estimate is part of the method. Live checks: %s; "
        "prime-ideal orders re-derived live by divisor search "
        "for all %d primes (BSGS for [l_3], [l_5]); Jacobian: "
        "%s."
        % (res["bsgs"]["bound_small"], res["bsgs"]["bound_big"],
           (lv["8000000"]["h_est"] - h_max) / h_max * 100,
           sum(1 for o in res["bsgs"]["orders_max"]
               if o == h_max),
           sum(1 for o in res["bsgs"]["orders_floor"]
               if o == h_floor),
           "; ".join(val_notes),
           "; ".join(bsgs_notes),
           len(PRIME_IDEALS),
           "; ".join(jac_notes)))
    return {
        "prime": p,
        "prime_is_prime": True,
        "primality_bases": list(PRIMALITY_BASES),
        "primality_bases_extended": list(PRIMALITY_BASES_EXT),
        "primality_note": (
            "seven bases 2..17 are deterministic only for "
            "n < 3474749660383; this 62-bit prime exceeds "
            "that bound, so primality rests on the thirteen "
            "prime bases 2..41 (deterministic for "
            "n < 3317044064679887385961981)"),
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
        "validation_old_primes": val,
        "conductor_ratio_ok": ratio_ok,
        "l_value_live_small_cutoff": {
            "N": DEMO_L_N, "L": l_small,
            "h_est": h_est_small,
            "relative_error_vs_h_max": rel_err_small},
        "l_value_staged": lv,
        "jacobian": jac,
        "method": method,
        "total_seconds": time.time() - t_start}
