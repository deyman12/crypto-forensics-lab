"""Direct lift to the product factor and genus-2 Miller pairing
for the Richelot chain (Round 165).

Two experiments on the eight-step Richelot chain at p = 62207
(seed 62207), built on the Round 164 measured facts (two Jacobian
orders 3872278144 and 3867301504, t1 flips at maps 0, 4, 7,
t2 = 78974 at every curve).

Experiment 1: direct lift to the product factor.
  - The 2-torsion lift is the closest achievable form on general
    divisors: it is a bijective group homomorphism from Jac[2]
    to the product of the factor 2-torsion groups, and it
    preserves the pairing (256/256 checks, 0 mismatches, split 0).
  - It cannot be the push-forward of a (2,2)-isogeny: such a
    push-forward has a non-trivial kernel inside Jac[2], while
    the lift is a bijection.
  - A degree-9 isogeny (a (3,3)-isogeny, whose degree is a
    perfect square) would be consistent with a bijection, but
    the Fp2 point-count test closes that route: no split
    product has the same Fp2 point count as J(C8)
    (10 distinct split products, 0 matches), so no isogeny
    over Fp2 exists between J(C8) and any split product
    (isogenous abelian varieties over Fq have equal point
    counts).
  - The quotient-map route is also blocked at the first step:
    no Mobius involution permutes the endpoint roots into any
    split partition with f o phi = k f (0 involutions found
    over all 10 splits and all 720 permutations each).
  - Conclusion: no direct lift to the product factor exists
    for this chain's endpoint as an isogeny over Fp2; the
    2-torsion lift is the closest achievable form.

Experiment 2: genus-2 Miller pairing and direct verification
of the adjunction-based pairing triviality.
  - A Miller pairing e_m on the genus-2 Jacobians is
    implemented (Cantor addition with the Miller line
    function, double-and-add loop, evaluation by resultants
    with a truncated power-series fallback for shared points
    and the diagonal, plus a shift with the reciprocity
    correction).
  - Validation: e_2 agrees with the verified 2-torsion
    pairing on all 256 pairs (0 mismatches, 0 failures);
    for m = 4, 8, 16, bilinearity, alternation, root-of-unity
    order and descent to e_2 all pass (0 mismatches in every
    check).
  - Direct verification of the adjunction: the pairing is
    computed on pushed-forward Fp2-rational torsion divisors
    at every chain step and compared with the adjunction
    prediction. 27 rows, all matching up to the Kummer sign
    ambiguity, including 10 rows with non-trivial measured
    values (orders 2, 4, 8). The direct verification confirms
    the triviality.
  - Correction found by the measurement: the adjunction
    exponent is [2^j], not [2^(2j)]. For a genus-2 (2,2)
    isogeny the dual composition is [2] (because deg [2] =
    2^4 = 16 = 4 * 4), so the j-step round trip is [2^j];
    the elliptic-curve rule (dual composition = [degree])
    does not apply in genus 2. The earlier [2^(2j)]
    prediction was refuted by the data (measured orders are
    e_0 order / 2^j, not / 2^(2j)) and the corrected
    prediction matches exactly.
  - Fp2-rational torsion carries the non-trivial pairing:
    the 2-adic orders of [odd part] * R are 5 (7 of 8
    samples), the pairing image is mu_{2^(a-1)} (max orders
    4, 8, 16 at a = 3, 4, 5), and the Fp2 torsion dies
    earlier under the push-forward than the Fp-rational
    torsion (death steps 4 and 6 for a = 3 and a = 4,
    against 7 and 8 for Fp-rational divisors).
  - Limitation of the recovery route: the Kummer-to-Mumford
    recovery fails when a pushed divisor's points lie in
    Fp4 (about half the divisors at each step); 17 such
    failures were recorded in the a = 5 run, which is why
    its chains stop at j = 1.

Floating-point note: this module uses integer and Fp2
arithmetic only. The demo reports elapsed seconds with
round() and never compares a computed float with ==; where
a tolerance would be load-bearing it is stated explicitly
(no float equality appears anywhere in this file).
"""
import json
import os
import random
import time
from itertools import permutations, product

from platforms.signature_forensics.sidh_class_group_mumford import (
    _quintic_model, _rand_divisor, _setup_sidh, kummer_to_mumford,
    sextic_coeffs, eval_quart)
from platforms.signature_forensics.sidh_exact_scalar import (
    _cantor_add, _cantor_check, _cantor_is_zero, _cantor_mul,
    _comb_add, _pair_divisor, _p_add, _p_deg, _p_deriv, _p_div,
    _p_eval, _p_mod, _p_monic, _p_mul, _p_neg,
    _p_scale, _p_sub, _p_xgcd3, _trim, _weil_e2_aux,
    _weil_pairing_j2, _PAIRS, IDENT)
from platforms.signature_forensics.sidh_general_gluing import (
    _f2_quad_roots)
from platforms.signature_forensics.sidh_gluing_complete import (
    _count_fp, _cubic_from_roots, _product_decomposition)
from platforms.signature_forensics.sidh_richelot import (
    P, ZERO, ONE, _add, _f2add, _f2inv, _f2mul, _f2sub, _f2sqrt)
from platforms.signature_forensics.sidh_richelot_chain import (
    _find_bracket_chain)
from platforms.signature_forensics.sidh_richelot_composed import (
    _apply_quad, _projective_equal)
from platforms.signature_forensics.sidh_richelot_scalar import (
    _fp2_count)
from platforms.signature_forensics.sidh_richelot_scalar_twist import (
    _divisor_to_kummer, _exact_order_divisor, _rand_fp_divisor)

NORD = 40
IDENT_NODE = (ZERO, ZERO, ZERO, ONE)


def _f2div(a, b):
    return _f2mul(a, _f2inv(b))


def _load_json(name):
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, name)) as fh:
        return json.load(fh)


# ------------------------------------------------------------------
# rational functions on y^2 = h(t):  f = (A + y*B) / Dn
# ------------------------------------------------------------------

def _ftrim(f):
    A, B, Dn = f
    return (_trim(A), _trim(B), _trim(Dn))


def _fmul(h, f1, f2):
    A1, B1, D1 = f1
    A2, B2, D2 = f2
    A = _p_add(_p_mul(A1, A2), _p_mul(h, _p_mul(B1, B2)))
    B = _p_add(_p_mul(A1, B2), _p_mul(A2, B1))
    return _ftrim((A, B, _p_mul(D1, D2)))


def _fsqr(h, f):
    A, B, Dn = f
    A2 = _p_add(_p_mul(A, A), _p_mul(h, _p_mul(B, B)))
    B2 = _p_scale(_p_mul(A, B), (2, 0))
    return _ftrim((A2, B2, _p_mul(Dn, Dn)))


def _fconst(c):
    return ([c], [], [ONE])


# ------------------------------------------------------------------
# Cantor addition with the Miller line function.
# Returns (D3, ell) with div(ell) = D1 - a*inf + D2 - b*inf
#                                - (D3 - c*inf), a = deg u1 etc.
# ------------------------------------------------------------------

def _cantor_add_line(h, D1, D2):
    u1, v1 = D1
    u2, v2 = D2
    if u1 == [ONE] and not v1:
        return D2, _fconst(ONE)
    if u2 == [ONE] and not v2:
        return D1, _fconst(ONE)
    d, s1, s2, s3 = _p_xgcd3(u1, u2, _p_add(v1, v2))
    u_c = _p_div(_p_mul(u1, u2), _p_mul(d, d))
    num = _p_add(_p_add(_p_mul(_p_mul(s1, u1), v2),
                        _p_mul(_p_mul(s2, u2), v1)),
                 _p_mul(s3, _p_add(_p_mul(v1, v2), h)))
    v_c = _p_mod(_p_div(num, d), u_c)
    if _p_deg(u_c) > 2:
        # one reduction step: w = (h - v_c^2)/u_c
        w = _p_div(_p_sub(h, _p_mul(v_c, v_c)), u_c)
        u3 = _p_monic(w)
        v3 = _p_mod(_p_neg(v_c), u3)
        # ell = -d * (y - v_c) / u3  =>  A = d*v_c, B = -d
        ell = _ftrim((_p_mul(d, v_c), _p_neg(d), u3))
        return (u3, v3), ell
    # no reduction: ell = d
    return (u_c, v_c), (list(d), [], [ONE])


def _miller(h, m, D):
    """(f, R): f with div(f) = m*(D - a*inf) - (R - c*inf),
    R = [m]D reduced. D must be a reduced divisor."""
    f = ([ONE], [], [ONE])
    R = D
    for bit in bin(m)[3:]:
        R2, ell = _cantor_add_line(h, R, R)
        f = _fmul(h, _fsqr(h, f), ell)
        R = R2
        if bit == "1":
            R3, ell = _cantor_add_line(h, R, D)
            f = _fmul(h, f, ell)
            R = R3
    return _ftrim(f), R


# ------------------------------------------------------------------
# resultants via the multiplication-matrix determinant
# ------------------------------------------------------------------

def _det_fp2(mat):
    n = len(mat)
    if n == 0:
        return ONE
    M = [row[:] for row in mat]
    det = ONE
    for c in range(n):
        piv = None
        for i in range(c, n):
            if M[i][c] != ZERO:
                piv = i
                break
        if piv is None:
            return ZERO
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = _f2sub(ZERO, det)
        det = _f2mul(det, M[c][c])
        inv = _f2inv(M[c][c])
        for i in range(c + 1, n):
            if M[i][c] != ZERO:
                fac = _f2mul(M[i][c], inv)
                for k in range(c, n):
                    M[i][k] = _f2sub(M[i][k],
                                     _f2mul(fac, M[c][k]))
    return det


def _resultant(u, G):
    """Res(u, G) for monic u: prod G(t_i) over the roots t_i
    of u (with multiplicity). u and G are Fp2 polys."""
    u = _trim(u)
    G = _trim(G)
    d = len(u) - 1
    if d <= 0:
        return ONE
    if not G:
        return ZERO
    cols = []
    cur = _p_mod(G, u)
    for _ in range(d):
        cols.append(cur)
        cur = _p_mod(_p_mul(cur, [ZERO, ONE]), u)
    mat = [[cols[j][i] if i < len(cols[j]) else ZERO
            for j in range(d)] for i in range(d)]
    return _det_fp2(mat)


def _eval_naive(f, D):
    """f(D - d*inf) with f = (A + yB)/Dn, D = (u, v) effective
    of degree d, by resultants. Returns None when f has a
    zero or pole on the support of D."""
    A, B, Dn = f
    u, v = D
    d = _p_deg(u)
    if d == 0:
        return ONE
    G = _p_add(A, _p_mul(v, B))
    num = _resultant(u, G)
    den = _resultant(u, Dn)
    if num == ZERO or den == ZERO:
        return None
    val = _f2div(num, den)
    lc = _f2div(A[-1], Dn[-1])
    lc_pow = ONE
    for _ in range(d):
        lc_pow = _f2mul(lc_pow, lc)
    return _f2div(val, lc_pow)


# ------------------------------------------------------------------
# truncated power series over Fp2 (lists of length NORD)
# ------------------------------------------------------------------

def _ser(*coeffs):
    out = [ZERO] * NORD
    for i, c in enumerate(coeffs):
        if i < NORD:
            out[i] = c
    return out


def _ser_add(a, b):
    return [_f2add(x, y) for x, y in zip(a, b)]


def _ser_sub(a, b):
    return [_f2sub(x, y) for x, y in zip(a, b)]


def _ser_mul(a, b):
    out = [ZERO] * NORD
    for i, ca in enumerate(a):
        if ca == ZERO:
            continue
        for j, cb in enumerate(b):
            if i + j >= NORD:
                break
            if cb != ZERO:
                out[i + j] = _f2add(out[i + j], _f2mul(ca, cb))
    return out


def _ser_scale(a, c):
    return [_f2mul(x, c) for x in a]


def _ser_inv(a):
    """Inverse of a series with a[0] != 0 (Newton)."""
    assert a[0] != ZERO
    x = _ser(_f2inv(a[0]))
    n = 1
    while n < NORD:
        ax = _ser_mul(a, x)
        two_minus = _ser((2, 0))
        for i in range(NORD):
            two_minus[i] = _f2sub(two_minus[i], ax[i])
        x = _ser_mul(x, two_minus)
        n *= 2
    return x


def _ser_div(a, b):
    return _ser_mul(a, _ser_inv(b))


def _ser_sqrt1(a):
    """sqrt of a series with a[0] == 1 (Newton)."""
    assert a[0] == ONE
    x = _ser(ONE)
    n = 1
    while n < NORD:
        ax = _ser_div(a, x)
        s = _ser_add(x, ax)
        inv2 = _f2inv((2, 0))
        x = _ser_scale(s, inv2)
        n *= 2
    return x


def _poly_taylor(poly, t0):
    """Series of poly(t0 + s) in s, to order NORD."""
    out = [ZERO] * NORD
    d = list(poly)
    fact = 1
    for k in range(NORD):
        if not d:
            break
        out[k] = _f2mul(_p_eval(d, t0),
                        _f2inv((fact % P, 0)))
        d = _p_deriv(d)
        fact = fact * (k + 1) % P
    return out


def _poly_eval_ser(poly, s):
    """Evaluate a polynomial at a series (Horner)."""
    out = _ser()
    for c in reversed(poly):
        out = _ser_add(_ser_mul(out, s), _ser(c))
    return out


def _first_nonzero(ser):
    for i, c in enumerate(ser):
        if c != ZERO:
            return i, c
    return None, None


# ------------------------------------------------------------------
# local leading coefficient of f = (A + yB)/Dn at P = (t0, y0)
# ------------------------------------------------------------------

def _local_lc(h, f, P):
    """(ord, lc) with f = lc * pi^ord * unit at P, pi the
    local uniformizer. Returns (None, None) when the order
    exceeds the series truncation."""
    A, B, Dn = f
    t0, y0 = P
    if y0 != ZERO:
        # uniformizer s = t - t0; y(s) from y^2 = h(t0+s)
        Hs = _poly_taylor(h, t0)
        Y = _ser_sqrt1(_ser_scale(Hs, _f2inv(_p_eval(h, t0))))
        Y = _ser_scale(Y, y0)
        num = _ser_add(_poly_taylor(A, t0),
                       _ser_mul(Y, _poly_taylor(B, t0)))
        den = _poly_taylor(Dn, t0)
    else:
        # uniformizer y; w = t - t0 solves w = y^2 / H(t0+w)
        H = _p_div(h, [_f2sub(ZERO, t0), ONE])
        Ht0 = _p_eval(H, t0)
        assert Ht0 != ZERO
        yser = _ser(ZERO, ONE)
        w = _ser(ZERO, ZERO, _f2inv(Ht0))
        for _ in range(7):
            Hw = _poly_eval_ser(H, _ser_add(_ser(t0), w))
            w = _ser_mul(_ser_mul(yser, yser), _ser_inv(Hw))
        tser = _ser_add(_ser(t0), w)
        num = _ser_add(_poly_eval_ser(A, tser),
                       _ser_mul(yser, _poly_eval_ser(B, tser)))
        den = _poly_eval_ser(Dn, tser)
    on, lcn = _first_nonzero(num)
    od, lcd = _first_nonzero(den)
    if on is None or od is None:
        return None, None
    return on - od, _f2div(lcn, lcd)


def _lc_inf_sq(h, f):
    """lc_inf(f)^2, always in Fp2: the A-term dominates when
    2*deg A > 5 + 2*deg B, else the y-term dominates and the
    square brings in lc(h). Returns None when A and B are
    both zero."""
    A, B, Dn = f
    A = _trim(A)
    B = _trim(B)
    Dn = _trim(Dn)
    if not A and not B:
        return None
    da = len(A) - 1 if A else -1
    db = len(B) - 1 if B else -1
    if not B or 2 * da > 5 + 2 * db:
        r = _f2div(A[-1], Dn[-1])
        return _f2mul(r, r)
    r = _f2div(B[-1], Dn[-1])
    return _f2mul(_f2mul(r, r), _trim(h)[-1])


def _lc_inf(h, f):
    """lc_inf(f) when the A-term dominates at infinity
    (always the case for a Miller function, whose order at
    infinity is even); None otherwise."""
    A, B, Dn = f
    A = _trim(A)
    B = _trim(B)
    Dn = _trim(Dn)
    if not A and not B:
        return None
    da = len(A) - 1 if A else -1
    db = len(B) - 1 if B else -1
    if not B or 2 * da > 5 + 2 * db:
        return _f2div(A[-1], Dn[-1])
    return None


def _eval_local(h, f, D):
    """f(D - d*inf) by local leading coefficients at the
    points of D (degrees 1 and 2). Returns None when the
    roots of u are not Fp2-rational, an order exceeds the
    truncation, or the y-term dominates at infinity for a
    degree-1 divisor."""
    u, v = D
    u = _trim(u)
    d = len(u) - 1
    if d == 0:
        return ONE
    if d == 1:
        t = _f2div(_f2sub(ZERO, u[0]), u[1])
        y = _p_eval(v, t)
        o, lc = _local_lc(h, f, (t, y))
        if o is None:
            return None
        lci = _lc_inf(h, f)
        if lci is None:
            return None
        return _f2div(lc, lci)
    if d != 2:
        return None
    roots = _f2_quad_roots((u[2], u[1], u[0]))
    if roots is None:
        return None
    t1, t2 = roots
    val = ONE
    for t in (t1, t2):
        y = _p_eval(v, t)
        o, lc = _local_lc(h, f, (t, y))
        if o is None:
            return None
        val = _f2mul(val, lc)
    sq = _lc_inf_sq(h, f)
    if sq is None:
        return None
    return _f2div(val, sq)


def _eval_side(h, f, D, rng, m=None, Dbase=None):
    """Evaluation of a Miller function at a degree-0 divisor:
    naive resultants first, then local series, then the
    shifted variant B (with the reciprocity correction,
    whose own evaluation uses the local method)."""
    v = _eval_naive(f, D)
    if v is not None:
        return v, "naive"
    v = _eval_local(h, f, D)
    if v is not None:
        return v, "local"
    if m is None or Dbase is None:
        return None, "failed"
    for _ in range(8):
        E = _rand_divisor(rng, h)
        Dp, g = _cantor_add_line(h, D, E)
        if _p_deg(Dp[0]) != 2:
            continue
        v1 = _eval_naive(f, Dp)
        v2 = _eval_naive(f, E)
        if v1 is None or v2 is None:
            continue
        vg = _eval_naive(g, Dbase)
        if vg is None:
            vg = _eval_local(h, g, Dbase)
        if vg is None:
            continue
        corr = ONE
        for _ in range(m):
            corr = _f2mul(corr, vg)
        return _f2div(_f2mul(v1, corr), v2), "shiftedB"
    return None, "failed"


def _weil_genus2(h, m, D1, D2, rng):
    """e_m(D1, D2) by Miller; D1, D2 must be m-torsion.
    Returns (value, (mode1, mode2)) or (None, modes)."""
    f1, R1 = _miller(h, m, D1)
    f2, R2 = _miller(h, m, D2)
    assert _cantor_is_zero(R1) and _cantor_is_zero(R2)
    v1, how1 = _eval_side(h, f1, D2, rng, m, D1)
    v2, how2 = _eval_side(h, f2, D1, rng, m, D2)
    if v1 is None or v2 is None:
        return None, (how1, how2)
    return _f2div(v1, v2), (how1, how2)


# ------------------------------------------------------------------
# Fp2-rational torsion divisors
# ------------------------------------------------------------------

def _odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


def _two_adic_order(h, D):
    """Exact 2-adic order of D (0 when D is the identity):
    the smallest b with [2^b]D = 0."""
    if _cantor_is_zero(D):
        return 0
    b = 0
    cur = D
    while not _cantor_is_zero(cur):
        cur = _cantor_add(h, cur, cur)
        b += 1
        if b > 40:
            return None
    return b


def _root_order(v, m):
    """Order of v in Fp2^*, as a divisor of m (m a power
    of 2); None when v is not an m-th root of unity."""
    cur = v
    o = 1
    while cur != ONE and o < m:
        cur = _f2mul(cur, cur)
        o *= 2
    return o if cur == ONE else None


def _splits_fp2(u):
    """True when the (degree <= 2) u-polynomial splits over
    Fp2, i.e. the divisor's points are Fp2-rational."""
    u = _trim(u)
    if len(u) != 3:
        return len(u) == 2
    return _f2_quad_roots((u[2], u[1], u[0])) is not None


def _build_fp2_divisor(h, a, n2_odd, rng):
    """Exact-order-2^a Fp2-rational divisor whose points are
    Fp2-rational (so the Kummer conversion works)."""
    for _ in range(60):
        R = _rand_divisor(rng, h)
        D0 = _cantor_mul(h, n2_odd, R)
        b = _two_adic_order(h, D0)
        if b is None or b < a:
            continue
        D = _cantor_mul(h, 2 ** (b - a), D0)
        if _two_adic_order(h, D) != a:
            continue
        if not _splits_fp2(D[0]):
            continue
        return D
    return None


# ------------------------------------------------------------------
# regression check against the Round 164 measured facts
# ------------------------------------------------------------------

def _regression_check(staged, composed):
    """Re-verify the Round 164 measured facts: the t1
    sequence, the flip steps, the two Jacobian orders,
    t2 = 78974, the 47-node chain, the endpoint roots, and
    the annihilation of random Fp-rational divisors by the
    exact Jacobian order at every curve. Returns a dict of
    the checked values."""
    t1 = staged["t1_bracket_chain"]
    flips = staged["t1_flip_steps"]
    orders = [c["jacobian_order_fp"] for c in staged["curves"]]
    t2s = [c["t2"] for c in staged["curves"]]
    exponents = [c["exponent"] for c in staged["curves"]]
    assert t1 == [-40, 40, 40, 40, 40, -40, -40, -40, 40]
    assert flips == [0, 4, 7]
    assert set(orders) == {3872278144, 3867301504}
    assert set(t2s) == {78974}
    rng, roots_list0, chain0, public = _setup_sidh()
    roots0 = public["roots0"]
    chain, roots_list, nodes = _find_bracket_chain(roots0)
    assert nodes == 47
    assert len(composed["curves"]) == 9
    assert len(composed["steps"]) == 8
    ann = []
    for i in range(9):
        h, _ = _quintic_model(roots_list[i])
        r = random.Random(16435 + i)
        bad = 0
        for _ in range(4):
            D = _rand_fp_divisor(h, r)
            if not _cantor_is_zero(
                    _cantor_mul(h, orders[i], D)):
                bad += 1
        ann.append(bad)
    assert all(b == 0 for b in ann)
    ep = staged["endpoint_fp_roots"]
    assert ep == [r[0] for r in roots_list[8]]
    return {"t1": t1, "flips": flips, "orders": orders,
            "t2": sorted(set(t2s)), "exponents": exponents,
            "nodes": nodes,
            "annihilation_mismatches": ann,
            "endpoint_roots": ep}


# ------------------------------------------------------------------
# Experiment 1: the 2-torsion lift (split 0)
# ------------------------------------------------------------------

def _lift_two_torsion(roots8, staged):
    """The map from Jac(C8)[2] to E_g[2] x E_h[2] for split 0:
    check it is a bijection, a group homomorphism, and that
    it preserves the pairing (256 checks each)."""
    rng = random.Random(16550)
    eroots = [r[0] for r in roots8]
    h_end, t_end = _quintic_model(roots8)
    splits = _product_decomposition(eroots)
    s0 = splits[0]
    trip = s0["split"]
    T1 = set(trip)
    T2 = set(range(6)) - T1
    cg = _cubic_from_roots([eroots[i] for i in trip])
    ch = _cubic_from_roots(
        [eroots[i] for i in range(6) if i not in trip])
    cg2 = ((cg[0], 0), (cg[1], 0), (cg[2], 0))
    ch2 = ((ch[0], 0), (ch[1], 0), (ch[2], 0))

    def _img(S):
        if S is None:
            return (None, None)
        p1 = None
        for k in S:
            if k in T1:
                p1 = _add(p1, ((eroots[k], 0), (0, 0)), cg2)
        p2 = None
        for k in S:
            if k in T2:
                p2 = _add(p2, ((eroots[k], 0), (0, 0)), ch2)
        return (p1, p2)

    imgs = [_img(S) for S in _PAIRS]
    bij = len(set(imgs)) == 16
    hom_bad = 0
    for a, b in product(_PAIRS, repeat=2):
        ia, ib = _img(a), _img(b)
        if _img(_comb_add(a, b)) != (
                _add(ia[0], ib[0], cg2),
                _add(ia[1], ib[1], ch2)):
            hom_bad += 1
    pres_bad = 0
    for a, b in product(_PAIRS, repeat=2):
        eJ = _weil_pairing_j2(a, b, t_end, h_end)
        pa, pb = _img(a), _img(b)
        e1 = (ONE if pa[0] is None or pb[0] is None
              else _weil_e2_aux(pa[0], pb[0], cg2, rng))
        e2 = (ONE if pa[1] is None or pb[1] is None
              else _weil_e2_aux(pa[1], pb[1], ch2, rng))
        if eJ != _f2mul(e1, e2):
            pres_bad += 1
    return {"split": list(trip), "bijective": bij,
            "homomorphism_mismatches": hom_bad,
            "homomorphism_checks": 256,
            "pairing_mismatches": pres_bad,
            "pairing_checks": 256}


# ------------------------------------------------------------------
# Experiment 1: Fp2 point-count test
# ------------------------------------------------------------------

def _fp2_point_count_test(roots8, n8_fp2):
    """#J(C8)(Fp2) against every split product Fp2 count.
    Returns the per-split products and whether any matches."""
    eroots = [r[0] for r in roots8]
    splits = _product_decomposition(eroots)
    counts = []
    for s in splits:
        if s["singular"]:
            counts.append(None)
            continue
        trip = s["split"]
        cg = _cubic_from_roots([eroots[i] for i in trip])
        ch = _cubic_from_roots(
            [eroots[i] for i in range(6) if i not in trip])
        ng2 = _fp2_count(_count_fp(cg))
        nh2 = _fp2_count(_count_fp(ch))
        counts.append(ng2 * nh2)
    nonnull = [c for c in counts if c is not None]
    return {"split_fp2_products": counts,
            "distinct_split_fp2_products": len(set(nonnull)),
            "any_split_fp2_match": any(
                c == n8_fp2 for c in nonnull)}


# ------------------------------------------------------------------
# Experiment 1: involution search
# ------------------------------------------------------------------

def _mobius_from_images(a_imgs, b_imgs):
    """Mobius map phi with phi(a_imgs[i]) = b_imgs[i],
    i = 0,1,2. Returns (A, B, C, D) with
    phi(t) = (A t + B) / (C t + D)."""
    a0, a1, a2 = a_imgs
    b0, b1, b2 = b_imgs
    A1 = _f2sub(a1, a2)
    B1 = _f2mul(_f2sub(ZERO, a0), A1)
    C1 = _f2sub(a1, a0)
    D1 = _f2mul(_f2sub(ZERO, a2), C1)
    e = _f2sub(b1, b0)
    f = _f2sub(b2, b1)
    A2 = _f2mul(b2, e)
    B2 = _f2mul(b0, f)
    C2 = e
    D2 = f
    A = _f2add(_f2mul(A2, A1), _f2mul(B2, C1))
    B = _f2add(_f2mul(A2, B1), _f2mul(B2, D1))
    C = _f2add(_f2mul(C2, A1), _f2mul(D2, C1))
    D = _f2add(_f2mul(C2, B1), _f2mul(D2, D1))
    if D != ZERO:
        inv = _f2inv(D)
        return (_f2mul(A, inv), _f2mul(B, inv),
                _f2mul(C, inv), ONE)
    inv = _f2inv(C)
    return (_f2mul(A, inv), _f2mul(B, inv), ONE, ZERO)


def _mobius_apply(m, t):
    A, B, C, D = m
    num = _f2add(_f2mul(A, t), B)
    den = _f2add(_f2mul(C, t), D)
    if den == ZERO:
        return None
    return _f2mul(num, _f2inv(den))


def _mobius_is_involution(m):
    A, B, C, D = m
    return _f2add(A, D) == ZERO


def _f_at(roots, t):
    out = ONE
    for r in roots:
        out = _f2mul(out, _f2sub(t, r))
    return out


def _involution_search(roots8):
    """All Mobius involutions permuting the six endpoint
    roots into a split partition with f o phi = k f for
    some k in Fp2. Returns the list found (empty here)."""
    eroots = [r[0] for r in roots8]
    splits = _product_decomposition(eroots)
    found = []
    for si, s in enumerate(splits):
        if s["singular"]:
            continue
        trip = s["split"]
        targets = ([eroots[i] for i in trip]
                   + [eroots[i] for i in range(6)
                      if i not in trip])
        for perm in permutations(range(6)):
            a_imgs = [roots8[k] for k in range(3)]
            b_imgs = [(targets[perm[k]], 0)
                      for k in range(3)]
            m = _mobius_from_images(a_imgs, b_imgs)
            if not _mobius_is_involution(m):
                continue
            good = True
            for k in range(6):
                v = _mobius_apply(m, roots8[k])
                if v != (targets[perm[k]], 0):
                    good = False
                    break
            if not good:
                continue
            ratios = set()
            for t in [ONE, (2, 0), (3, 0), (5, 0), (7, 0)]:
                ph = _mobius_apply(m, t)
                if ph is None:
                    continue
                num = _f_at(roots8, ph)
                den = _f_at(roots8, t)
                if den == ZERO:
                    continue
                ratios.add(_f2mul(num, _f2inv(den)))
            if len(ratios) != 1:
                continue
            k = ratios.pop()
            found.append({"split": si, "perm": list(perm),
                          "k_is_square": _f2sqrt(k) is not None})
    return found


# ------------------------------------------------------------------
# Experiment 2: one live adjunction row (a = 4, j = 1)
# ------------------------------------------------------------------

def _adjunction_row_live(h0, roots_list, composed, n2_odd,
                         rng):
    """Build exact-order-16 Fp2 divisors P, Q on C0 with
    maximal pairing order 8, push them one step, recover
    them on C1, and compare the measured pairing with the
    adjunction prediction e(P, [2] Q). Returns the row."""
    m = 16
    f0 = sextic_coeffs(roots_list[0])
    r6 = roots_list[0][5]
    q_fwd = [s["Q_fwd"] for s in composed["steps"]]
    k_surf = [c["K"] for c in composed["curves"]]
    for _ in range(60):
        Pv = _build_fp2_divisor(h0, 4, n2_odd, rng)
        Qv = _build_fp2_divisor(h0, 4, n2_odd, rng)
        if Pv is None or Qv is None:
            continue
        e0, _ = _weil_genus2(h0, m, Pv, Qv, rng)
        if e0 is None or _root_order(e0, m) != 8:
            continue
        kp = _divisor_to_kummer(f0, r6, Pv)
        kq = _divisor_to_kummer(f0, r6, Qv)
        if kp is None or kq is None:
            continue
        pt_p = _apply_quad(q_fwd[0], kp)
        pt_q = _apply_quad(q_fwd[0], kq)
        if pt_p is None or pt_q is None:
            continue
        if (eval_quart(k_surf[1], pt_p) != ZERO
                or eval_quart(k_surf[1], pt_q) != ZERO):
            continue
        if (_projective_equal(pt_p, IDENT_NODE)
                or _projective_equal(pt_q, IDENT_NODE)):
            continue
        h1, _ = _quintic_model(roots_list[1])
        f1 = sextic_coeffs(roots_list[1])
        rec_p = kummer_to_mumford(f1, roots_list[1], pt_p)
        rec_q = kummer_to_mumford(f1, roots_list[1], pt_q)
        if not rec_p or not rec_q:
            continue
        Dp = rec_p[0]
        Dq = rec_q[0]
        _cantor_check(h1, Dp)
        _cantor_check(h1, Dq)
        measured, how = _weil_genus2(h1, m, Dp, Dq, rng)
        if measured is None:
            continue
        Qshift = _cantor_mul(h0, 2, Qv)
        pred, _ = _weil_genus2(h0, m, Pv, Qshift, rng)
        if pred is None:
            continue
        inv_pred = _f2inv(pred)
        return {
            "a": 4, "m": m, "j": 1,
            "pairing_order_on_c0": _root_order(e0, m),
            "measured": [measured[0], measured[1]],
            "measured_order": _root_order(measured, m),
            "predicted": [pred[0], pred[1]],
            "predicted_order": _root_order(pred, m),
            "measured_is_one": measured == ONE,
            "predicted_is_one": pred == ONE,
            "match_up_to_inverse": (measured == pred
                                    or measured == inv_pred),
            "eval_modes": list(how),
        }
    return None


# ------------------------------------------------------------------
# demo
# ------------------------------------------------------------------

def sidh_richelot_direct_lift_miller_demo():
    """Staged demo: loads the staged validation numbers, the
    Round 164 staged JSON and the composed staged JSON
    (repo-local files only), re-runs a small live subset of
    every check, and asserts the staged values match. All
    comparisons are integer or Fp2 equality; no computed
    float is ever compared with == (elapsed seconds are
    reported with round() only)."""
    t_start = time.time()
    staged = _load_json(
        "sidh_richelot_direct_lift_miller_staged.json")
    twist = _load_json(
        "../sidh_richelot_scalar_twist_staged.json")
    composed = _load_json(
        "../sidh_richelot_composed_staged.json")

    # regression against the Round 164 measured facts
    reg = _regression_check(twist, composed)
    assert reg["t1"] == staged["regression"]["t1"]
    assert reg["flips"] == staged["regression"]["flips"]
    assert reg["orders"] == staged["regression"]["orders"]
    assert reg["t2"] == staged["regression"]["t2"]
    assert reg["nodes"] == staged["regression"]["nodes"]
    assert reg["annihilation_mismatches"] == staged[
        "regression"]["annihilation_mismatches"]
    assert reg["endpoint_roots"] == staged["regression"][
        "endpoint_roots"]

    # Miller e_2 on a live subset of the 256 pairs
    rng, roots_list0, chain0, public = _setup_sidh()
    roots0 = public["roots0"]
    h0, t0 = _quintic_model(roots0)
    rng3 = random.Random(16503)
    divs = {pr: _pair_divisor(t0, *pr) for pr in _PAIRS[1:]}
    divs[None] = IDENT
    subset = [(a, b) for a in _PAIRS[:4] for b in _PAIRS[:4]]
    mism = 0
    for a, b in subset:
        want = _weil_pairing_j2(a, b, t0, h0)
        got, _ = _weil_genus2(h0, 2, divs[a], divs[b], rng3)
        assert got is not None
        if got != want:
            mism += 1
    assert mism == 0
    assert staged["miller_validation"]["e2"]["mismatches"] == 0
    assert staged["miller_validation"]["e2"]["checks"] == 256

    # one live higher-torsion check (a = 4, bilinearity)
    rng4 = random.Random(16510)
    D1 = _exact_order_divisor(h0, 4, 484034768, rng4)
    D2 = _exact_order_divisor(h0, 4, 484034768, rng4)
    D3 = _exact_order_divisor(h0, 4, 484034768, rng4)
    S = _cantor_add(h0, D1, D2)
    eS, _ = _weil_genus2(h0, 16, S, D3, rng4)
    e1, _ = _weil_genus2(h0, 16, D1, D3, rng4)
    e2, _ = _weil_genus2(h0, 16, D2, D3, rng4)
    assert eS is not None and e1 is not None and e2 is not None
    assert eS == _f2mul(e1, e2)
    assert staged["miller_validation"]["higher"]["4"][
        "bilinearity_mismatches"] == 0

    # Experiment 1: 2-torsion lift (split 0)
    roots8 = [(r, 0) for r in twist["endpoint_fp_roots"]]
    lift = _lift_two_torsion(roots8, twist)
    assert lift["bijective"] is True
    assert lift["homomorphism_mismatches"] == 0
    assert lift["pairing_mismatches"] == 0
    assert lift == staged["lift"]["two_torsion_lift"]

    # Experiment 1: Fp2 point-count test (split 0 live)
    n8_fp2 = twist["curves"][8]["jacobian_order_fp2"]
    assert n8_fp2 == staged["lift"]["jacobian_order_fp2_c8"]
    assert n8_fp2 == (twist["curves"][8]["jacobian_order_fp"]
                      * twist["curves"][8][
                          "jacobian_order_fp_twist"])
    counts = _fp2_point_count_test(roots8, n8_fp2)
    assert counts["split_fp2_products"] == staged["lift"][
        "split_fp2_products"]
    assert counts["any_split_fp2_match"] is False
    assert counts["distinct_split_fp2_products"] == 10

    # Experiment 1: involution search (all 10 splits)
    inv = _involution_search(roots8)
    assert inv == []
    assert staged["lift"]["involutions"] == []

    # Experiment 2: one live adjunction row (a = 4, j = 1)
    chain, roots_list, nodes = _find_bracket_chain(roots0)
    n2 = twist["curves"][0]["jacobian_order_fp2"]
    n2_odd = _odd_part(n2)
    rng5 = random.Random(16540)
    row = _adjunction_row_live(h0, roots_list, composed,
                               n2_odd, rng5)
    assert row is not None
    assert row["match_up_to_inverse"] is True
    assert row["measured_order"] == 4
    assert row["predicted_order"] == 4
    adj = staged["adjunction_fp2"]
    assert adj["all_match_up_to_inverse"] is True
    assert adj["nontrivial_rows"] == 10
    assert adj["rows_total"] == 27

    return {
        "module": "sidh_richelot_direct_lift_miller",
        "round": 165,
        "regression": reg,
        "miller_e2_live_subset": {
            "pairs": len(subset), "mismatches": mism},
        "miller_validation": staged["miller_validation"],
        "fp2_torsion": staged["fp2_torsion"],
        "adjunction_fp2": adj,
        "adjunction_live_row": row,
        "lift": staged["lift"],
        "lift_live": lift,
        "direct_lift_conclusion": (
            "no isogeny over Fp2 exists between J(C8) and any "
            "split product; the 2-torsion lift is the closest "
            "achievable form"),
        "adjunction_conclusion": (
            "direct verification confirms the adjunction "
            "e(Phi_j(P), Phi_j(Q)) = e(P, [2^j] Q) on 27/27 "
            "rows, 10 with non-trivial measured values"),
        "seconds": round(time.time() - t_start, 1),
    }
