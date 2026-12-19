"""Fp4 Kummer-to-Mumford recovery and lift tests for the
Richelot chain (Round 166).

This module continues the Round 165 work on the eight-step
Richelot chain at p = 62207 (seed 62207). Round 165 showed
that the direct lift to the product factor does not exist
over Fp2 (no split product matches #J(C8)(Fp2); no Mobius
involution over Fp2), and that the genus-2 Miller pairing
directly confirms the adjunction triviality 27/27, with
the corrected exponent [2^j]. Its open limitation was the
Kummer-to-Mumford recovery: it fails when a pushed
divisor's points lie in Fp4 (about half the divisors at
each step; 17 failures in the a = 5 run), which is why
the a = 5 chains stopped at j = 1.

This module removes that limitation by working over Fp4:

- Fp4 arithmetic is implemented explicitly as
  Fp4 = Fp2[j] / (j^2 - (1, 2)), where (1, 2) in Fp2 has
  norm 5, a non-square mod 62207, hence is a non-square
  in Fp2 (verified live: _f2sqrt((1, 2)) is None). The
  square root in Fp4 is implemented by the norm-formula
  algorithm (see _f4sqrt), and quadratic roots over Fp4
  by _f4_quad_roots.
- Cantor arithmetic, the Kummer surface maps, the
  Kummer-to-Mumford recovery, the divisor-to-Kummer
  conversion, and the genus-2 Miller pairing (Cantor
  addition with the Miller line function, double-and-add,
  resultant evaluation with a truncated power-series
  fallback for shared points and the diagonal, plus the
  shift with the reciprocity correction) are all ported
  to Fp4. The Fp4 Miller pairing is validated against
  the verified Fp2 Miller pairing on Fp2-rational
  divisors (e_2 on all 256 pair-divisor pairs, 0
  mismatches; higher m by bilinearity, alternation,
  root-of-unity order and descent).
- With Fp4 recovery the a = 5 chains complete to j = 2
  and j = 3: a pushed divisor is defined over Fp2, so
  its u-polynomial has Fp2 coefficients and degree at
  most 2, hence its points always lie in Fp4 (a degree-2
  Fp2-rational divisor's points are defined over at
  most the quadratic extension of Fp2). The recovery
  therefore cannot fail for the same reason it failed
  over Fp2. The completed rows keep confirming the
  adjunction e(Phi_j(P), Phi_j(Q)) = e(P, [2^j] Q).
- The isogeny / involution tests are repeated over Fp4:
  the Fp4 point-count test (#J(C8)(Fp4) against the 10
  split products' Fp4 counts, computed from the
  Frobenius traces by Newton identities) and the Mobius
  involution search over Fp4 (10 splits x 720
  permutations, with Fp4 arithmetic). The Fp4
  point-count test is decisive for isogenies over Fp4
  to any of the 10 split products (isogenous abelian
  varieties over Fq have equal point counts over Fq);
  the involution search is exhaustive over the same
  candidate maps (the endpoint roots are Fp-rational,
  so every candidate Mobius map is Fp-rational and Fp4
  adds no new candidates).

Floating-point note: this module uses integer, Fp2 and
Fp4 arithmetic only. The demo reports elapsed seconds
with round() and never compares a computed float with
==; where a tolerance would be load-bearing it is stated
explicitly (no float equality appears anywhere in this
file).
"""
import json
import os
import random
import time
from itertools import permutations

from platforms.signature_forensics.sidh_class_group_mumford import (
    _quintic_model, _rand_divisor, _setup_sidh, kummer_to_mumford,
    sextic_coeffs, eval_quart)
from platforms.signature_forensics.sidh_exact_scalar import (
    _cantor_add, _cantor_check, _cantor_is_zero, _cantor_mul,
    _pair_divisor, _p_eval, _quintic_model as _quintic_model_es,
    _weil_pairing_j2, _PAIRS, IDENT)
from platforms.signature_forensics.sidh_general_gluing import (
    _f2_quad_roots)
from platforms.signature_forensics.sidh_gluing_complete import (
    _count_fp, _cubic_from_roots, _product_decomposition)
from platforms.signature_forensics.sidh_richelot import (
    P, ZERO, ONE, _f2add, _f2inv, _f2mul, _f2sqrt, _f2sub)
from platforms.signature_forensics.sidh_richelot_chain import (
    _find_bracket_chain)
from platforms.signature_forensics.sidh_richelot_composed import (
    _apply_quad, _projective_equal, load_staged_data)
from platforms.signature_forensics.round_165.sidh_richelot_direct_lift_miller import (
    _build_fp2_divisor, _cantor_add_line, _f2div, _miller,
    _odd_part, _regression_check, _root_order, _two_adic_order,
    _weil_genus2)
from platforms.signature_forensics.sidh_richelot_scalar import (
    _fp2_count)
from platforms.signature_forensics.sidh_richelot_scalar_twist import (
    _divisor_to_kummer, _exact_order_divisor, _rand_fp_divisor)

NORD = 40
IDENT_NODE = (ZERO, ZERO, ZERO, ONE)

# ------------------------------------------------------------------
# Fp4 = Fp2[j] / (j^2 - D4), D4 = (1, 2) in Fp2.
# Norm(1 + 2i) = 1 + 4 = 5, and 5 is a non-square mod 62207
# (Legendre symbol -1), so D4 is a non-square in Fp2 and
# j^2 - D4 is irreducible over Fp2. Elements are pairs
# (a, b) of Fp2 elements, meaning a + b*j.
# ------------------------------------------------------------------

D4 = (1, 2)
F4ZERO = (ZERO, ZERO)
F4ONE = (ONE, ZERO)


def _f4(a):
    """Embed an Fp2 element in Fp4."""
    return (a, ZERO)


def _f4add(a, b):
    return (_f2add(a[0], b[0]), _f2add(a[1], b[1]))


def _f4sub(a, b):
    return (_f2sub(a[0], b[0]), _f2sub(a[1], b[1]))


def _f4neg(a):
    return (_f2sub(ZERO, a[0]), _f2sub(ZERO, a[1]))


def _f4mul(a, b):
    return (_f2add(_f2mul(a[0], b[0]),
                   _f2mul(D4, _f2mul(a[1], b[1]))),
            _f2add(_f2mul(a[0], b[1]),
                   _f2mul(a[1], b[0])))


def _f4norm(a):
    return _f2sub(_f2mul(a[0], a[0]),
                  _f2mul(D4, _f2mul(a[1], a[1])))


def _f4inv(a):
    ni = _f2inv(_f4norm(a))
    return (_f2mul(a[0], ni),
            _f2mul(_f2sub(ZERO, a[1]), ni))


def _f4div(a, b):
    return _f4mul(a, _f4inv(b))


def _f4sq(a):
    return _f4mul(a, a)


def _f4sqrt(x):
    """Square root in Fp4, or None when x is a non-square.

    For x = a + b*j with b != 0, a root y = c + d*j must
    satisfy c^2 + d^2*D4 = a and 2*c*d = b, so w = c^2 is
    a root of w^2 - a*w + b^2*D4/4 = 0, whose discriminant
    is the norm N(x) = a^2 - b^2*D4. Hence N(x) must be a
    square in Fp2, and exactly one of the two roots
    (a +/- sqrt(N(x)))/2 is a square in Fp2 (their product
    is b^2*D4/4 and D4 is a non-square). For b == 0 the
    root is either in Fp2 (sqrt(a)) or purely in j
    (sqrt(a/D4))."""
    a, b = x
    if x == F4ZERO:
        return F4ZERO
    if b == ZERO:
        c = _f2sqrt(a)
        if c is not None:
            return (c, ZERO)
        q = _f2sqrt(_f2mul(a, _f2inv(D4)))
        if q is not None:
            return (ZERO, q)
        return None
    s = _f2sqrt(_f4norm(x))
    if s is None:
        return None
    half = _f2inv((2, 0))
    for w in (_f2mul(_f2add(a, s), half),
              _f2mul(_f2sub(a, s), half)):
        c = _f2sqrt(w)
        if c is None:
            continue
        d = _f2mul(b, _f2inv(_f2mul((2, 0), c)))
        y = (c, d)
        if _f4sq(y) == x:
            return y
    return None


def _f4_quad_roots(g):
    """Roots of a*x^2 + b*x + c over Fp4, or None if the
    quadratic does not split over Fp4."""
    a, b, c = g
    s = _f4sqrt(_f4sub(_f4mul(b, b),
                       _f4mul(_f4((4, 0)), _f4mul(a, c))))
    if s is None:
        return None
    two_a_inv = _f4inv(_f4mul(_f4((2, 0)), a))
    r1 = _f4mul(_f4add(_f4neg(b), s), two_a_inv)
    r2 = _f4mul(_f4sub(_f4neg(b), s), two_a_inv)
    return (r1, r2)


def _f4_root_order(v, m):
    """Order of v in Fp4^*, as a divisor of m (m a power
    of 2); None when v is not an m-th root of unity."""
    cur = v
    o = 1
    while cur != F4ONE and o < m:
        cur = _f4mul(cur, cur)
        o *= 2
    return o if cur == F4ONE else None


def _f4_is_in_fp2(v):
    """True when the Fp4 element lies in the embedded Fp2."""
    return v[1] == ZERO


# ------------------------------------------------------------------
# polynomials over Fp4 (lists of Fp4 coeffs, lowest first)
# ------------------------------------------------------------------

def _q_trim(a):
    a = list(a)
    while a and a[-1] == F4ZERO:
        a.pop()
    return a


def _q_deg(a):
    return len(_q_trim(a)) - 1


def _q_add(a, b):
    n = max(len(a), len(b))
    return _q_trim([_f4add(a[i] if i < len(a) else F4ZERO,
                           b[i] if i < len(b) else F4ZERO)
                    for i in range(n)])


def _q_sub(a, b):
    n = max(len(a), len(b))
    return _q_trim([_f4sub(a[i] if i < len(a) else F4ZERO,
                           b[i] if i < len(b) else F4ZERO)
                    for i in range(n)])


def _q_neg(a):
    return _q_trim([_f4neg(c) for c in a])


def _q_mul(a, b):
    if not a or not b:
        return []
    out = [F4ZERO] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == F4ZERO:
            continue
        for j, cb in enumerate(b):
            if cb == F4ZERO:
                continue
            out[i + j] = _f4add(out[i + j], _f4mul(ca, cb))
    return _q_trim(out)


def _q_scale(a, s):
    if s == F4ZERO:
        return []
    return _q_trim([_f4mul(c, s) for c in a])


def _q_divmod(a, b):
    """q, r with a = q*b + r, deg r < deg b."""
    a = _q_trim(a)
    b = _q_trim(b)
    assert b, "division by the zero polynomial"
    inv_lead = _f4inv(b[-1])
    q = [F4ZERO] * max(0, len(a) - len(b) + 1)
    r = list(a)
    while r and len(r) >= len(b):
        k = len(r) - len(b)
        coef = _f4mul(r[-1], inv_lead)
        q[k] = coef
        for j in range(len(b)):
            r[k + j] = _f4sub(r[k + j], _f4mul(coef, b[j]))
        r = _q_trim(r)
    return _q_trim(q), _q_trim(r)


def _q_mod(a, b):
    return _q_divmod(a, b)[1]


def _q_div(a, b):
    q, r = _q_divmod(a, b)
    assert not r, "inexact polynomial division"
    return q


def _q_monic(a):
    a = _q_trim(a)
    if not a:
        return []
    return _q_scale(a, _f4inv(a[-1]))


def _q_eval(a, x):
    out = F4ZERO
    for c in reversed(a):
        out = _f4add(_f4mul(out, x), c)
    return out


def _q_deriv(a):
    return _q_trim([_f4mul(_f4((i % P, 0)), c)
                    for i, c in enumerate(a) if i > 0])


def _q_xgcd(a, b):
    """(d, s, t) with s*a + t*b = d, d monic."""
    a, b = _q_trim(a), _q_trim(b)
    if not a:
        return _q_monic(b), [], [F4ONE]
    if not b:
        return _q_monic(a), [F4ONE], []
    s0, s1 = [F4ONE], []
    t0, t1 = [], [F4ONE]
    while b:
        q, r = _q_divmod(a, b)
        a, b = b, r
        s0, s1 = s1, _q_sub(s0, _q_mul(q, s1))
        t0, t1 = t1, _q_sub(t0, _q_mul(q, t1))
    inv = _f4inv(a[-1])
    return _q_scale(a, inv), _q_scale(s0, inv), _q_scale(t0, inv)


def _q_xgcd3(a, b, c):
    """(d, s1, s2, s3) with s1*a + s2*b + s3*c = d, d monic."""
    d1, s_a, s_b = _q_xgcd(a, b)
    d, t1, t2 = _q_xgcd(d1, c)
    return d, _q_mul(t1, s_a), _q_mul(t1, s_b), t2


def _q_embed_poly(poly):
    """Embed an Fp2 polynomial (list of Fp2 coeffs) in Fp4."""
    return [_f4(c) for c in poly]


# ------------------------------------------------------------------
# Cantor arithmetic on y^2 = h(t), h a quintic over Fp4
# ------------------------------------------------------------------

IDENT4 = ([F4ONE], [])


def _q_cantor_check(h, D):
    """The Mumford invariants: u monic, deg v < deg u,
    deg u <= 2, u | h - v^2."""
    u, v = D
    assert u and u[-1] == F4ONE, "u is not monic"
    assert _q_deg(v) < _q_deg(u), "deg v >= deg u"
    assert _q_deg(u) <= 2, "divisor is not reduced"
    assert not _q_mod(_q_sub(h, _q_mul(v, v)), u), \
        "u does not divide h - v^2"


def _q_cantor_reduce(h, D):
    u, v = _q_monic(_q_trim(D[0])), _q_trim(D[1])
    v = _q_mod(v, u)
    while _q_deg(u) > 2:
        w = _q_div(_q_sub(h, _q_mul(v, v)), u)
        u = _q_monic(w)
        v = _q_mod(_q_neg(v), u)
    return (u, v)


def _q_cantor_add(h, D1, D2):
    """Cantor composition + reduction over Fp4."""
    u1, v1 = D1
    u2, v2 = D2
    d, s1, s2, s3 = _q_xgcd3(u1, u2, _q_add(v1, v2))
    u = _q_div(_q_mul(u1, u2), _q_mul(d, d))
    num = _q_add(_q_add(_q_mul(_q_mul(s1, u1), v2),
                        _q_mul(_q_mul(s2, u2), v1)),
                 _q_mul(s3, _q_add(_q_mul(v1, v2), h)))
    v = _q_mod(_q_div(num, d), u)
    return _q_cantor_reduce(h, (u, v))


def _q_cantor_neg(D):
    u, v = D
    return (u, _q_mod(_q_neg(v), u))


def _q_cantor_mul(h, k, D):
    R = IDENT4
    B = D
    while k:
        if k & 1:
            R = _q_cantor_add(h, R, B)
        B = _q_cantor_add(h, B, B)
        k >>= 1
    return R


def _q_cantor_is_zero(D):
    return D[0] == [F4ONE] and not D[1]


def _q_two_adic_order(h, D):
    """Exact 2-adic order of D (0 when D is the identity):
    the smallest b with [2^b]D = 0."""
    if _q_cantor_is_zero(D):
        return 0
    b = 0
    cur = D
    while not _q_cantor_is_zero(cur):
        cur = _q_cantor_add(h, cur, cur)
        b += 1
        if b > 40:
            return None
    return b


# ------------------------------------------------------------------
# Kummer surface over Fp4
# ------------------------------------------------------------------

def _q_F0(f, x1, x2):
    """Polar form: F0(x1,x2) with F0(x,x) = 2 f(x)."""
    s = _f4add(x1, x2)
    pr = _f4mul(x1, x2)
    t = _f4mul(_f4((2, 0)), f[0])
    t = _f4add(t, _f4mul(f[1], s))
    t = _f4add(t, _f4mul(_f4mul(_f4((2, 0)), f[2]), pr))
    t = _f4add(t, _f4mul(_f4mul(f[3], pr), s))
    t = _f4add(t, _f4mul(_f4mul(_f4((2, 0)), f[4]),
                         _f4mul(pr, pr)))
    t = _f4add(t, _f4mul(_f4mul(f[5], _f4mul(pr, pr)), s))
    t = _f4add(t, _f4mul(_f4mul(_f4((2, 0)), f[6]),
                         _f4mul(_f4mul(pr, pr), pr)))
    return t


def _q_kummer(f, pts):
    """Kummer coordinates of the divisor (P1)+(P2)-inf+-inf-
    on the sextic model over Fp4. pts = [(x1,y1),(x2,y2)]
    with y_i^2 = f(x_i)."""
    (x1, y1), (x2, y2) = pts
    k1 = F4ONE
    k2 = _f4add(x1, x2)
    k3 = _f4mul(x1, x2)
    d = _f4sub(x1, x2)
    num = _f4sub(_f4mul(_f4((2, 0)), _f4mul(y1, y2)),
                 _q_F0(f, x1, x2))
    k4 = _f4mul(num, _f4inv(_f4mul(d, d)))
    return (k1, k2, k3, k4)


def _q_eval_quad(coeffs, k):
    """Evaluate a quadratic form (10 Fp4 coefficients over
    MONOMIALS) at a Kummer point."""
    from platforms.signature_forensics.sidh_class_group_mumford import (
        MONOMIALS)
    out = F4ZERO
    for c, (i, j) in zip(coeffs, MONOMIALS):
        if c != F4ZERO:
            out = _f4add(out, _f4mul(c, _f4mul(k[i], k[j])))
    return out


def _q_eval_quart(coeffs, k):
    """Evaluate a quartic form (35 Fp4 coefficients over
    QUART) at a Kummer point."""
    from platforms.signature_forensics.sidh_class_group_mumford import (
        QUART)
    out = F4ZERO
    for c, (i, j, m, n) in zip(coeffs, QUART):
        if c != F4ZERO:
            out = _f4add(out, _f4mul(c, _f4mul(_f4mul(k[i], k[j]),
                                            _f4mul(k[m], k[n]))))
    return out


def _q_embed_quad_map(Q):
    """Embed an Fp2 quadratic Kummer map in Fp4."""
    return [[_f4(c) for c in row] for row in Q]


def _q_apply_quad(Q4, k):
    """One quadratic Kummer map over Fp4: Q(k), or None
    when the image is the zero vector."""
    out = tuple(_q_eval_quad(Q4[i], k) for i in range(4))
    if not any(v != F4ZERO for v in out):
        return None
    return out


def _q_projective_equal(a, b):
    """Projective equality of two nonzero Kummer points
    over Fp4: all 2x2 minors of [a;b] vanish."""
    if (not any(v != F4ZERO for v in a)
            or not any(v != F4ZERO for v in b)):
        return False
    return all(_f4sub(_f4mul(a[i], b[j]),
                      _f4mul(a[j], b[i])) == F4ZERO
               for i in range(4) for j in range(i + 1, 4))


def _q_solve_quad(a, b, c):
    """Roots of a*x^2 + b*x + c over Fp4, or None when the
    quadratic does not split over Fp4 (or has a double
    root, returned as a 1-list)."""
    if a == F4ZERO:
        if b == F4ZERO:
            return None
        return [_f4mul(_f4neg(c), _f4inv(b))]
    disc = _f4sub(_f4mul(b, b),
                  _f4mul(_f4((4, 0)), _f4mul(a, c)))
    sq = _f4sqrt(disc)
    if sq is None:
        return None
    inv2a = _f4inv(_f4mul(_f4((2, 0)), a))
    return [_f4mul(_f4add(_f4neg(b), sq), inv2a),
            _f4mul(_f4sub(_f4neg(b), sq), inv2a)]


def _q_kummer_to_mumford(f, roots, k):
    """Kummer point k -> candidate Mumford divisors (u,v)
    on the quintic model over Fp4, one per sign choice
    (D' vs -D'), or None if degenerate (in particular
    when k1 == 0, as for the identity node). This is the
    Fp4 port of kummer_to_mumford: the quadratic for the
    sextic x-coordinates and the square roots of f(x) are
    taken in Fp4, so it succeeds exactly when the
    divisor's points lie in Fp4."""
    if k[0] == F4ZERO:
        return None
    inv = _f4inv(k[0])
    k = tuple(_f4mul(v, inv) for v in k)
    xs = _q_solve_quad(F4ONE, _f4neg(k[1]), k[2])
    if xs is None or len(xs) != 2:
        return None
    x1, x2 = xs
    if x1 == x2:
        return None
    d = _f4sub(x1, x2)
    d2 = _f4mul(d, d)
    prod = _f4mul(_f4add(_f4mul(k[3], d2), _q_F0(f, x1, x2)),
                  _f4inv(_f4((2, 0))))
    y1 = _f4sqrt(_q_eval(f, x1))
    y2 = _f4sqrt(_q_eval(f, x2))
    if y1 is None or y2 is None:
        return None
    if _f4mul(y1, y2) != prod:
        y2 = _f4neg(y2)
        if _f4mul(y1, y2) != prod:
            return None
    r6 = roots[5]
    out = []
    for sgn in (1, -1):
        yy1 = y1 if sgn == 1 else _f4neg(y1)
        yy2 = y2 if sgn == 1 else _f4neg(y2)
        pts = []
        for (x, y) in ((x1, yy1), (x2, yy2)):
            if x == r6:
                pts.append(None)
                continue
            t = _f4inv(_f4sub(x, r6))
            Y = _f4mul(y, _f4mul(_f4mul(t, t), t))
            pts.append((t, Y))
        if pts[0] is None and pts[1] is None:
            out.append(([F4ONE], []))
            continue
        if pts[0] is None or pts[1] is None:
            (t0, Y0) = pts[0] if pts[0] is not None else pts[1]
            out.append(([_f4neg(t0), F4ONE], [Y0]))
            continue
        (t1, Y1), (t2, Y2) = pts
        if t1 == t2:
            continue
        u = [_f4mul(t1, t2), _f4neg(_f4add(t1, t2)), F4ONE]
        slope = _f4mul(_f4sub(Y2, Y1), _f4inv(_f4sub(t2, t1)))
        v = [_f4sub(Y1, _f4mul(slope, t1)), slope]
        out.append((u, v))
    return out


def _q_divisor_to_kummer(f, r6, D):
    """Sextic-model Kummer point of a Mumford divisor
    (u, v) on the quintic model over Fp4: (t, y) ->
    (r6 + 1/t, y/t^3), the point at infinity -> (r6, 0).
    The sign of y is irrelevant on Kummer coordinates.
    Returns None for the identity, for a point with
    t = 0, or for coincident sextic x-coordinates. This
    is the Fp4 port of _divisor_to_kummer: the quadratic
    for the quintic t-coordinates is solved in Fp4, so
    it succeeds exactly when the divisor's points lie
    in Fp4."""
    u, v = D
    if _q_cantor_is_zero(D):
        return None
    if len(u) == 1:
        return None
    if len(u) == 2:
        t1 = _f4div(_f4neg(u[0]), u[1])
        pts_q = [(t1, _q_eval(v, t1)), None]
    else:
        g = (u[2], u[1], u[0])
        rr = _f4_quad_roots(g)
        if rr is None:
            return None
        t1, t2 = rr
        pts_q = [(t1, _q_eval(v, t1)),
                 (t2, _q_eval(v, t2))]
    pts_s = []
    for pt in pts_q:
        if pt is None:
            pts_s.append((r6, F4ZERO))
        else:
            t, y = pt
            if t == F4ZERO:
                return None
            x = _f4add(r6, _f4inv(t))
            t3 = _f4mul(_f4mul(t, t), t)
            pts_s.append((x, _f4div(y, t3)))
    if pts_s[0][0] == pts_s[1][0]:
        return None
    return _q_kummer(f, pts_s)


def _q_rand_divisor(rng, h):
    """Random divisor on the quintic model y^2 = h(t)
    over Fp4, as (u, v)."""
    def rand_point():
        while True:
            t = ((rng.randrange(P), rng.randrange(P)),
                 (rng.randrange(P), rng.randrange(P)))
            y = _f4sqrt(_q_eval(h, t))
            if y is not None:
                return (t, y)

    def deg1(pt):
        (x0, y0) = pt
        return ([_f4neg(x0), F4ONE], [y0])

    return _q_cantor_add(h, deg1(rand_point()),
                         deg1(rand_point()))


def _q_embed_divisor(D):
    """Embed an Fp2 Mumford divisor in Fp4."""
    return ([_f4(c) for c in D[0]], [_f4(c) for c in D[1]])


def _q_embed_kummer(k):
    """Embed an Fp2 Kummer point in Fp4."""
    return tuple(_f4(c) for c in k)


# ------------------------------------------------------------------
# rational functions on y^2 = h(t) over Fp4: f = (A + y*B) / Dn
# ------------------------------------------------------------------

def _q_ftrim(f):
    A, B, Dn = f
    return (_q_trim(A), _q_trim(B), _q_trim(Dn))


def _q_fmul(h, f1, f2):
    A1, B1, D1 = f1
    A2, B2, D2 = f2
    A = _q_add(_q_mul(A1, A2), _q_mul(h, _q_mul(B1, B2)))
    B = _q_add(_q_mul(A1, B2), _q_mul(A2, B1))
    return _q_ftrim((A, B, _q_mul(D1, D2)))


def _q_fsqr(h, f):
    A, B, Dn = f
    A2 = _q_add(_q_mul(A, A), _q_mul(h, _q_mul(B, B)))
    B2 = _q_scale(_q_mul(A, B), _f4((2, 0)))
    return _q_ftrim((A2, B2, _q_mul(Dn, Dn)))


def _q_fconst(c):
    return ([c], [], [F4ONE])


# ------------------------------------------------------------------
# Cantor addition with the Miller line function over Fp4.
# Returns (D3, ell) with div(ell) = D1 - a*inf + D2 - b*inf
#                                - (D3 - c*inf), a = deg u1 etc.
# ------------------------------------------------------------------

def _q_cantor_add_line(h, D1, D2):
    u1, v1 = D1
    u2, v2 = D2
    if u1 == [F4ONE] and not v1:
        return D2, _q_fconst(F4ONE)
    if u2 == [F4ONE] and not v2:
        return D1, _q_fconst(F4ONE)
    d, s1, s2, s3 = _q_xgcd3(u1, u2, _q_add(v1, v2))
    u_c = _q_div(_q_mul(u1, u2), _q_mul(d, d))
    num = _q_add(_q_add(_q_mul(_q_mul(s1, u1), v2),
                        _q_mul(_q_mul(s2, u2), v1)),
                 _q_mul(s3, _q_add(_q_mul(v1, v2), h)))
    v_c = _q_mod(_q_div(num, d), u_c)
    if _q_deg(u_c) > 2:
        # one reduction step: w = (h - v_c^2)/u_c
        w = _q_div(_q_sub(h, _q_mul(v_c, v_c)), u_c)
        u3 = _q_monic(w)
        v3 = _q_mod(_q_neg(v_c), u3)
        # ell = -d * (y - v_c) / u3  =>  A = d*v_c, B = -d
        ell = _q_ftrim((_q_mul(d, v_c), _q_neg(d), u3))
        return (u3, v3), ell
    # no reduction: ell = d
    return (u_c, v_c), (list(d), [], [F4ONE])


def _q_miller(h, m, D):
    """(f, R): f with div(f) = m*(D - a*inf) - (R - c*inf),
    R = [m]D reduced. D must be a reduced divisor."""
    f = ([F4ONE], [], [F4ONE])
    R = D
    for bit in bin(m)[3:]:
        R2, ell = _q_cantor_add_line(h, R, R)
        f = _q_fmul(h, _q_fsqr(h, f), ell)
        R = R2
        if bit == "1":
            R3, ell = _q_cantor_add_line(h, R, D)
            f = _q_fmul(h, f, ell)
            R = R3
    return _q_ftrim(f), R


# ------------------------------------------------------------------
# resultants via the multiplication-matrix determinant (Fp4)
# ------------------------------------------------------------------

def _q_det(mat):
    n = len(mat)
    if n == 0:
        return F4ONE
    M = [row[:] for row in mat]
    det = F4ONE
    for c in range(n):
        piv = None
        for i in range(c, n):
            if M[i][c] != F4ZERO:
                piv = i
                break
        if piv is None:
            return F4ZERO
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = _f4neg(det)
        det = _f4mul(det, M[c][c])
        inv = _f4inv(M[c][c])
        for i in range(c + 1, n):
            if M[i][c] != F4ZERO:
                fac = _f4mul(M[i][c], inv)
                for k in range(c, n):
                    M[i][k] = _f4sub(M[i][k],
                                     _f4mul(fac, M[c][k]))
    return det


def _q_resultant(u, G):
    """Res(u, G) for monic u: prod G(t_i) over the roots t_i
    of u (with multiplicity). u and G are Fp4 polys."""
    u = _q_trim(u)
    G = _q_trim(G)
    d = len(u) - 1
    if d <= 0:
        return F4ONE
    if not G:
        return F4ZERO
    cols = []
    cur = _q_mod(G, u)
    for _ in range(d):
        cols.append(cur)
        cur = _q_mod(_q_mul(cur, [F4ZERO, F4ONE]), u)
    mat = [[cols[j][i] if i < len(cols[j]) else F4ZERO
            for j in range(d)] for i in range(d)]
    return _q_det(mat)


def _q_eval_naive(f, D):
    """f(D - d*inf) with f = (A + yB)/Dn, D = (u, v) effective
    of degree d, by resultants. Returns None when f has a
    zero or pole on the support of D."""
    A, B, Dn = f
    u, v = D
    d = _q_deg(u)
    if d == 0:
        return F4ONE
    G = _q_add(A, _q_mul(v, B))
    num = _q_resultant(u, G)
    den = _q_resultant(u, Dn)
    if num == F4ZERO or den == F4ZERO:
        return None
    val = _f4div(num, den)
    lc = _f4div(A[-1], Dn[-1])
    lc_pow = F4ONE
    for _ in range(d):
        lc_pow = _f4mul(lc_pow, lc)
    return _f4div(val, lc_pow)


# ------------------------------------------------------------------
# truncated power series over Fp4 (lists of length NORD)
# ------------------------------------------------------------------

def _q_ser(*coeffs):
    out = [F4ZERO] * NORD
    for i, c in enumerate(coeffs):
        if i < NORD:
            out[i] = c
    return out


def _q_ser_add(a, b):
    return [_f4add(x, y) for x, y in zip(a, b)]


def _q_ser_sub(a, b):
    return [_f4sub(x, y) for x, y in zip(a, b)]


def _q_ser_mul(a, b):
    out = [F4ZERO] * NORD
    for i, ca in enumerate(a):
        if ca == F4ZERO:
            continue
        for j, cb in enumerate(b):
            if i + j >= NORD:
                break
            if cb != F4ZERO:
                out[i + j] = _f4add(out[i + j], _f4mul(ca, cb))
    return out


def _q_ser_scale(a, c):
    return [_f4mul(x, c) for x in a]


def _q_ser_inv(a):
    """Inverse of a series with a[0] != 0 (Newton)."""
    assert a[0] != F4ZERO
    x = _q_ser(_f4inv(a[0]))
    n = 1
    while n < NORD:
        ax = _q_ser_mul(a, x)
        two_minus = _q_ser(_f4((2, 0)))
        for i in range(NORD):
            two_minus[i] = _f4sub(two_minus[i], ax[i])
        x = _q_ser_mul(x, two_minus)
        n *= 2
    return x


def _q_ser_div(a, b):
    return _q_ser_mul(a, _q_ser_inv(b))


def _q_ser_sqrt1(a):
    """sqrt of a series with a[0] == 1 (Newton)."""
    assert a[0] == F4ONE
    x = _q_ser(F4ONE)
    n = 1
    while n < NORD:
        ax = _q_ser_div(a, x)
        s = _q_ser_add(x, ax)
        inv2 = _f4inv(_f4((2, 0)))
        x = _q_ser_scale(s, inv2)
        n *= 2
    return x


def _q_poly_taylor(poly, t0):
    """Series of poly(t0 + s) in s, to order NORD."""
    out = [F4ZERO] * NORD
    d = list(poly)
    fact = 1
    for k in range(NORD):
        if not d:
            break
        out[k] = _f4mul(_q_eval(d, t0),
                        _f4inv(_f4((fact % P, 0))))
        d = _q_deriv(d)
        fact = fact * (k + 1) % P
    return out


def _q_poly_eval_ser(poly, s):
    """Evaluate a polynomial at a series (Horner)."""
    out = _q_ser()
    for c in reversed(poly):
        out = _q_ser_add(_q_ser_mul(out, s), _q_ser(c))
    return out


def _q_first_nonzero(ser):
    for i, c in enumerate(ser):
        if c != F4ZERO:
            return i, c
    return None, None


# ------------------------------------------------------------------
# local leading coefficient of f = (A + yB)/Dn at P = (t0, y0)
# ------------------------------------------------------------------

def _q_local_lc(h, f, P):
    """(ord, lc) with f = lc * pi^ord * unit at P, pi the
    local uniformizer. Returns (None, None) when the order
    exceeds the series truncation."""
    A, B, Dn = f
    t0, y0 = P
    if y0 != F4ZERO:
        # uniformizer s = t - t0; y(s) from y^2 = h(t0+s)
        Hs = _q_poly_taylor(h, t0)
        Y = _q_ser_sqrt1(_q_ser_scale(Hs, _f4inv(_q_eval(h, t0))))
        Y = _q_ser_scale(Y, y0)
        num = _q_ser_add(_q_poly_taylor(A, t0),
                         _q_ser_mul(Y, _q_poly_taylor(B, t0)))
        den = _q_poly_taylor(Dn, t0)
    else:
        # uniformizer y; w = t - t0 solves w = y^2 / H(t0+w)
        H = _q_div(h, [_f4sub(F4ZERO, t0), F4ONE])
        Ht0 = _q_eval(H, t0)
        assert Ht0 != F4ZERO
        yser = _q_ser(F4ZERO, F4ONE)
        w = _q_ser(F4ZERO, F4ZERO, _f4inv(Ht0))
        for _ in range(7):
            Hw = _q_poly_eval_ser(H, _q_ser_add(_q_ser(t0), w))
            w = _q_ser_mul(_q_ser_mul(yser, yser), _q_ser_inv(Hw))
        tser = _q_ser_add(_q_ser(t0), w)
        num = _q_ser_add(_q_poly_eval_ser(A, tser),
                         _q_ser_mul(yser, _q_poly_eval_ser(B, tser)))
        den = _q_poly_eval_ser(Dn, tser)
    on, lcn = _q_first_nonzero(num)
    od, lcd = _q_first_nonzero(den)
    if on is None or od is None:
        return None, None
    return on - od, _f4div(lcn, lcd)


def _q_lc_inf_sq(h, f):
    """lc_inf(f)^2, always in Fp4: the A-term dominates when
    2*deg A > 5 + 2*deg B, else the y-term dominates and the
    square brings in lc(h). Returns None when A and B are
    both zero."""
    A, B, Dn = f
    A = _q_trim(A)
    B = _q_trim(B)
    Dn = _q_trim(Dn)
    if not A and not B:
        return None
    da = len(A) - 1 if A else -1
    db = len(B) - 1 if B else -1
    if not B or 2 * da > 5 + 2 * db:
        r = _f4div(A[-1], Dn[-1])
        return _f4mul(r, r)
    r = _f4div(B[-1], Dn[-1])
    return _f4mul(_f4mul(r, r), _q_trim(h)[-1])


def _q_lc_inf(h, f):
    """lc_inf(f) when the A-term dominates at infinity
    (always the case for a Miller function, whose order at
    infinity is even); None otherwise."""
    A, B, Dn = f
    A = _q_trim(A)
    B = _q_trim(B)
    Dn = _q_trim(Dn)
    if not A and not B:
        return None
    da = len(A) - 1 if A else -1
    db = len(B) - 1 if B else -1
    if not B or 2 * da > 5 + 2 * db:
        return _f4div(A[-1], Dn[-1])
    return None


def _q_eval_local(h, f, D):
    """f(D - d*inf) by local leading coefficients at the
    points of D (degrees 1 and 2). Returns None when the
    roots of u are not Fp4-rational, an order exceeds the
    truncation, or the y-term dominates at infinity for a
    degree-1 divisor."""
    u, v = D
    u = _q_trim(u)
    d = len(u) - 1
    if d == 0:
        return F4ONE
    if d == 1:
        t = _f4div(_f4neg(u[0]), u[1])
        y = _q_eval(v, t)
        o, lc = _q_local_lc(h, f, (t, y))
        if o is None:
            return None
        lci = _q_lc_inf(h, f)
        if lci is None:
            return None
        return _f4div(lc, lci)
    if d != 2:
        return None
    roots = _f4_quad_roots((u[2], u[1], u[0]))
    if roots is None:
        return None
    t1, t2 = roots
    val = F4ONE
    for t in (t1, t2):
        y = _q_eval(v, t)
        o, lc = _q_local_lc(h, f, (t, y))
        if o is None:
            return None
        val = _f4mul(val, lc)
    sq = _q_lc_inf_sq(h, f)
    if sq is None:
        return None
    return _f4div(val, sq)


def _q_eval_side(h, f, D, rng, m=None, Dbase=None):
    """Evaluation of a Miller function at a degree-0 divisor:
    naive resultants first, then local series, then the
    shifted variant B (with the reciprocity correction,
    whose own evaluation uses the naive method first and
    the local method as a fallback)."""
    v = _q_eval_naive(f, D)
    if v is not None:
        return v, "naive"
    v = _q_eval_local(h, f, D)
    if v is not None:
        return v, "local"
    if m is None or Dbase is None:
        return None, "failed"
    for _ in range(16):
        E = _q_rand_divisor(rng, h)
        Dp, g = _q_cantor_add_line(h, D, E)
        if _q_deg(Dp[0]) != 2:
            continue
        v1 = _q_eval_naive(f, Dp)
        v2 = _q_eval_naive(f, E)
        if v1 is None or v2 is None:
            continue
        vg = _q_eval_naive(g, Dbase)
        if vg is None:
            vg = _q_eval_local(h, g, Dbase)
        if vg is None:
            continue
        corr = F4ONE
        for _ in range(m):
            corr = _f4mul(corr, vg)
        return _f4div(_f4mul(v1, corr), v2), "shiftedB"
    return None, "failed"


def _q_weil_genus2(h, m, D1, D2, rng):
    """e_m(D1, D2) by Miller over Fp4; D1, D2 must be
    m-torsion. Returns (value, (mode1, mode2)) or
    (None, modes)."""
    f1, R1 = _q_miller(h, m, D1)
    f2, R2 = _q_miller(h, m, D2)
    assert _q_cantor_is_zero(R1) and _q_cantor_is_zero(R2)
    v1, how1 = _q_eval_side(h, f1, D2, rng, m, D1)
    v2, how2 = _q_eval_side(h, f2, D1, rng, m, D2)
    if v1 is None or v2 is None:
        return None, (how1, how2)
    return _f4div(v1, v2), (how1, how2)


# ------------------------------------------------------------------
# JSON helpers
# ------------------------------------------------------------------

def _load_json(name):
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, name)) as fh:
        return json.load(fh)


def _f2_json(v):
    return [v[0], v[1]]


def _f4_json(v):
    return [[v[0][0], v[0][1]], [v[1][0], v[1][1]]]


def _div4_json(D):
    return [[_f4_json(c) for c in D[0]],
            [_f4_json(c) for c in D[1]]]


def _q_needs_fp4(D):
    """True when the Fp4 divisor's points do NOT lie in
    Fp2: the u-polynomial (whose coefficients always lie
    in Fp2 for an Fp2-rational divisor) does not split
    over Fp2. Such a divisor is exactly the case the
    Fp2 Kummer-to-Mumford recovery cannot handle."""
    u = D[0]
    if len(u) <= 2:
        return False
    u2 = [c[0] for c in u]
    return _f2_quad_roots((u2[2], u2[1], u2[0])) is None


# ------------------------------------------------------------------
# Fp4 chain completion: the a = 5 chains to j = 2, 3
# ------------------------------------------------------------------

def _fp4_chain_completion(composed, roots_list, n2_odd, seed=16605,
                          samples=3, jmax=3):
    """Complete the a = 5 adjunction chains to j = jmax with
    Fp4 Kummer-to-Mumford recovery.

    For each sample, exact-order-32 Fp2-rational divisors
    P, Q on C0 with pairing order 16 are built, pushed
    step by step through the Richelot chain (Kummer point
    via _divisor_to_kummer on Fp2 at step 0 and via
    _q_divisor_to_kummer on Fp4 afterwards, quadratic
    Kummer map, Fp4 recovery), and the genus-2 Miller
    pairing over Fp4 on the pushed divisors at C_j is
    compared with the adjunction prediction e(P, [2^j] Q)
    computed over Fp2 on C0. Returns (rows, stats)."""
    h0, _ = _quintic_model(roots_list[0])
    f0 = sextic_coeffs(roots_list[0])
    r6_0 = roots_list[0][5]
    # Per-curve Fp4 data: quintic, sextic, roots, Kummer
    # quartic, and the forward quadratic Kummer maps.
    h4 = []
    f4 = []
    roots4 = []
    K4 = []
    for j in range(jmax + 1):
        hj, _ = _quintic_model(roots_list[j])
        h4.append(_q_embed_poly(hj))
        f4.append(_q_embed_poly(sextic_coeffs(roots_list[j])))
        roots4.append([_f4(r) for r in roots_list[j]])
        K4.append([_f4(c) for c in composed["curves"][j]["K"]])
    Q4 = [_q_embed_quad_map(composed["steps"][j]["Q_fwd"])
          for j in range(jmax)]
    rng = random.Random(seed)
    rng_m = random.Random(seed + 100)
    rows = []
    stats = {"samples": samples, "tries": 0,
             "recovery_failures": 0, "on_surface_failures": 0,
             "kummer_none": 0, "divisors_recovered": 0,
             "divisors_needing_fp4": 0}
    t0 = time.time()
    for s in range(samples):
        # Build P, Q with pairing order 16 on C0.
        found = None
        for _ in range(60):
            stats["tries"] += 1
            Pv = _build_fp2_divisor(h0, 5, n2_odd, rng)
            Qv = _build_fp2_divisor(h0, 5, n2_odd, rng)
            if Pv is None or Qv is None:
                continue
            e0, _ = _weil_genus2(h0, 32, Pv, Qv, rng)
            if e0 is None or _root_order(e0, 32) != 16:
                continue
            found = (Pv, Qv, e0)
            break
        assert found is not None, "no a=5 sample found"
        Pv, Qv, e0 = found
        # Adjunction predictions over Fp2 on C0.
        pred = {}
        for j in range(1, jmax + 1):
            Qshift = _cantor_mul(h0, 2 ** j, Qv)
            pj, _ = _weil_genus2(h0, 32, Pv, Qshift, rng)
            assert pj is not None
            pred[j] = pj
        curP, curQ = Pv, Qv
        for j in range(1, jmax + 1):
            hj, _ = _quintic_model(roots_list[j])
            # Kummer points of the current divisors.
            if j == 1:
                kP = _divisor_to_kummer(f0, r6_0, curP)
                kQ = _divisor_to_kummer(f0, r6_0, curQ)
                if kP is None or kQ is None:
                    stats["kummer_none"] += 1
                    break
                kP4 = _q_embed_kummer(kP)
                kQ4 = _q_embed_kummer(kQ)
            else:
                kP4 = _q_divisor_to_kummer(f4[j - 1],
                                           roots4[j - 1][5], curP)
                kQ4 = _q_divisor_to_kummer(f4[j - 1],
                                           roots4[j - 1][5], curQ)
                if kP4 is None or kQ4 is None:
                    stats["kummer_none"] += 1
                    break
            pt_p = _q_apply_quad(Q4[j - 1], kP4)
            pt_q = _q_apply_quad(Q4[j - 1], kQ4)
            if pt_p is None or pt_q is None:
                stats["kummer_none"] += 1
                break
            on_surf = (_q_eval_quart(K4[j], pt_p) == F4ZERO
                       and _q_eval_quart(K4[j], pt_q) == F4ZERO)
            if not on_surf:
                stats["on_surface_failures"] += 1
                break
            rec_p = _q_kummer_to_mumford(f4[j], roots4[j], pt_p)
            rec_q = _q_kummer_to_mumford(f4[j], roots4[j], pt_q)
            if not rec_p or not rec_q:
                stats["recovery_failures"] += 1
                break
            Dp = rec_p[0]
            Dq = rec_q[0]
            _q_cantor_check(h4[j], Dp)
            _q_cantor_check(h4[j], Dq)
            stats["divisors_recovered"] += 2
            need_p = _q_needs_fp4(Dp)
            need_q = _q_needs_fp4(Dq)
            if need_p:
                stats["divisors_needing_fp4"] += 1
            if need_q:
                stats["divisors_needing_fp4"] += 1
            measured, how = _q_weil_genus2(h4[j], 32, Dp, Dq,
                                           rng_m)
            if measured is None:
                stats["recovery_failures"] += 1
                break
            pj = pred[j]
            inv_pj = _f2inv(pj)
            in_fp2 = _f4_is_in_fp2(measured)
            match = (in_fp2
                     and (measured[0] == pj
                          or measured[0] == inv_pj))
            rows.append({
                "a": 5, "m": 32, "j": j, "sample": s,
                "pairing_order_on_c0": 16,
                "measured": (_f2_json(measured[0])
                             if in_fp2 else _f4_json(measured)),
                "measured_in_fp2": in_fp2,
                "measured_order": _f4_root_order(measured, 32),
                "predicted": _f2_json(pj),
                "predicted_order": _root_order(pj, 32),
                "measured_is_one": measured == F4ONE,
                "predicted_is_one": pj == ONE,
                "match_up_to_inverse": match,
                "eval_modes": list(how),
                "on_kummer_surface": on_surf,
                "recovered_divisor_in_fp2": all(
                    _f4_is_in_fp2(c) for c in Dp[0] + Dp[1]
                    + Dq[0] + Dq[1]),
                "needs_fp4": need_p or need_q,
            })
            curP, curQ = Dp, Dq
    stats["seconds"] = round(time.time() - t0, 1)
    return rows, stats


# ------------------------------------------------------------------
# Fp4 point-count test
# ------------------------------------------------------------------

def _jac_fp_counts(t1, t2):
    """#J(Fp), #J(Fp2), #J(Fp4) for a genus-2 Jacobian with
    Frobenius traces t1, t2, by Newton identities on the
    four Frobenius eigenvalues. Also returns #J(Fp2) by
    the twist product #J(Fp2) * #J_twist(Fp2) as a
    cross-check of the Fp4 value."""
    e1, e2, e3, e4 = t1, t2, P * t1, P * P
    pw = {0: 4}
    pw[1] = e1
    pw[2] = e1 * pw[1] - 2 * e2
    pw[3] = e1 * pw[2] - e2 * pw[1] + 3 * e3
    pw[4] = e1 * pw[3] - e2 * pw[2] + e3 * pw[1] - 4 * e4
    pw[5] = e1 * pw[4] - e2 * pw[3] + e3 * pw[2] - e4 * pw[1]
    pw[6] = e1 * pw[5] - e2 * pw[4] + e3 * pw[3] - e4 * pw[2]
    pw[7] = e1 * pw[6] - e2 * pw[5] + e3 * pw[4] - e4 * pw[3]
    pw[8] = e1 * pw[7] - e2 * pw[6] + e3 * pw[5] - e4 * pw[4]

    def count(n):
        pn = pw[n]
        p2n = pw[2 * n]
        return (1 - pn + (pn * pn - p2n) // 2
                - (P ** n) * pn + P ** (2 * n))

    n_fp = count(1)
    n_fp2 = count(2)
    n_fp4 = count(4)
    # Twist cross-check: #J(Fp4) = #J(Fp2) * #J_twist(Fp2)
    # with the twist's eigenvalues -alpha_i^2.
    p2 = pw[2]
    p4 = pw[4]
    e2_2 = (p2 * p2 - p4) // 2
    n_twist_fp2 = (1 + p2 + e2_2 + (P * P) * p2 + P ** 4)
    return {"fp": n_fp, "fp2": n_fp2, "fp4": n_fp4,
            "fp4_via_twist": n_fp2 * n_twist_fp2,
            "twist_fp2": n_twist_fp2}


def _ell_fp4_count(n_fp):
    """#E(Fp4) for an elliptic curve over Fp with #E(Fp) =
    n_fp: #E(Fp2) * #E_twist(Fp2), where the Fp2 trace is
    t^2 - 2p and the twist negates it."""
    t = P + 1 - n_fp
    tr2 = t * t - 2 * P
    return (P * P + 1 - tr2) * (P * P + 1 + tr2)


def _fp4_point_count_test(roots8):
    """#J(C8)(Fp4) against every split product's Fp4 count.
    Returns the per-split products and whether any
    matches. The Fp4 Jacobian count comes from the
    staged traces (t1, t2) = (40, 78974)."""
    counts = _jac_fp_counts(40, 78974)
    eroots = [r[0] for r in roots8]
    splits = _product_decomposition(eroots)
    products = []
    for s in splits:
        if s["singular"]:
            products.append(None)
            continue
        trip = s["split"]
        cg = _cubic_from_roots([eroots[i] for i in trip])
        ch = _cubic_from_roots(
            [eroots[i] for i in range(6) if i not in trip])
        ng4 = _ell_fp4_count(_count_fp(cg))
        nh4 = _ell_fp4_count(_count_fp(ch))
        products.append(ng4 * nh4)
    nonnull = [c for c in products if c is not None]
    return {"jacobian_fp4": counts["fp4"],
            "jacobian_fp4_via_twist": counts["fp4_via_twist"],
            "jacobian_fp": counts["fp"],
            "jacobian_fp2": counts["fp2"],
            "split_fp4_products": products,
            "distinct_split_fp4_products": len(set(nonnull)),
            "any_split_fp4_match": any(
                c == counts["fp4"] for c in nonnull)}


# ------------------------------------------------------------------
# Mobius involution search over Fp4
# ------------------------------------------------------------------

def _f4_mobius_from_images(a_imgs, b_imgs):
    """Mobius map phi with phi(a_imgs[i]) = b_imgs[i],
    i = 0,1,2. Returns (A, B, C, D) with
    phi(t) = (A t + B) / (C t + D), over Fp4."""
    a0, a1, a2 = a_imgs
    b0, b1, b2 = b_imgs
    A1 = _f4sub(a1, a2)
    B1 = _f4mul(_f4neg(a0), A1)
    C1 = _f4sub(a1, a0)
    D1 = _f4mul(_f4neg(a2), C1)
    e = _f4sub(b1, b0)
    f = _f4sub(b2, b1)
    A2 = _f4mul(b2, e)
    B2 = _f4mul(b0, f)
    C2 = e
    D2 = f
    A = _f4add(_f4mul(A2, A1), _f4mul(B2, C1))
    B = _f4add(_f4mul(A2, B1), _f4mul(B2, D1))
    C = _f4add(_f4mul(C2, A1), _f4mul(D2, C1))
    D = _f4add(_f4mul(C2, B1), _f4mul(D2, D1))
    if D != F4ZERO:
        inv = _f4inv(D)
        return (_f4mul(A, inv), _f4mul(B, inv),
                _f4mul(C, inv), F4ONE)
    inv = _f4inv(C)
    return (_f4mul(A, inv), _f4mul(B, inv), F4ONE, F4ZERO)


def _f4_mobius_apply(m, t):
    A, B, C, D = m
    num = _f4add(_f4mul(A, t), B)
    den = _f4add(_f4mul(C, t), D)
    if den == F4ZERO:
        return None
    return _f4mul(num, _f4inv(den))


def _f4_mobius_is_involution(m):
    A, B, C, D = m
    return _f4add(A, D) == F4ZERO


def _f4_at(roots, t):
    out = F4ONE
    for r in roots:
        out = _f4mul(out, _f4sub(t, r))
    return out


def _f4_involution_search(roots8):
    """All Mobius involutions permuting the six endpoint
    roots into a split partition with f o phi = k f for
    some k in Fp4. The roots are Fp-rational, so every
    candidate map is Fp-rational and the search is the
    same 10 splits x 720 permutations as over Fp2, now
    carried out with Fp4 arithmetic. Returns the list
    found (empty here)."""
    eroots = [_f4((r[0], 0)) for r in roots8]
    roots8_4 = [_f4(r) for r in roots8]
    splits = _product_decomposition([r[0] for r in roots8])
    test_pts = [_f4((c, 0)) for c in (ONE, (2, 0), (3, 0),
                                      (5, 0), (7, 0))]
    found = []
    for si, s in enumerate(splits):
        if s["singular"]:
            continue
        trip = s["split"]
        targets = ([eroots[i] for i in trip]
                   + [eroots[i] for i in range(6)
                      if i not in trip])
        for perm in permutations(range(6)):
            a_imgs = [roots8_4[k] for k in range(3)]
            b_imgs = [targets[perm[k]] for k in range(3)]
            m = _f4_mobius_from_images(a_imgs, b_imgs)
            if not _f4_mobius_is_involution(m):
                continue
            good = True
            for k in range(6):
                v = _f4_mobius_apply(m, roots8_4[k])
                if v != targets[perm[k]]:
                    good = False
                    break
            if not good:
                continue
            ratios = set()
            for t in test_pts:
                ph = _f4_mobius_apply(m, t)
                if ph is None:
                    continue
                num = _f4_at(roots8_4, ph)
                den = _f4_at(roots8_4, t)
                if den == F4ZERO:
                    continue
                ratios.add(_f4mul(num, _f4inv(den)))
            if len(ratios) != 1:
                continue
            k = ratios.pop()
            found.append({"split": si, "perm": list(perm),
                          "k_is_square": _f4sqrt(k) is not None})
    return found


# ------------------------------------------------------------------
# Fp4 Miller validation against the verified Fp2 Miller
# ------------------------------------------------------------------

def _fp4_miller_validation(h0, t0, n2_odd):
    """Validate the Fp4 Miller pairing against the verified
    Fp2 pairing on Fp2-rational divisors embedded in Fp4.
    Returns the validation dict."""
    h04 = _q_embed_poly(h0)
    rng = random.Random(16610)
    out = {}
    t0s = time.time()
    # Cantor line agreement over Fp4.
    mism = 0
    for _ in range(60):
        D1 = _q_rand_divisor(rng, h04)
        D2 = _q_rand_divisor(rng, h04)
        D3, _ = _q_cantor_add_line(h04, D1, D2)
        if D3 != _q_cantor_add(h04, D1, D2):
            mism += 1
    out["cantor_line_agreement"] = {"mismatches": mism,
                                    "trials": 60}
    # e_2 on all 256 pair-divisor pairs.
    divs = {pr: _pair_divisor(t0, *pr) for pr in _PAIRS[1:]}
    divs[None] = IDENT
    mism = 0
    fails = 0
    modes = {}
    for a in _PAIRS:
        for b in _PAIRS:
            want = _weil_pairing_j2(a, b, t0, h0)
            got, how = _q_weil_genus2(
                h04, 2, _q_embed_divisor(divs[a]),
                _q_embed_divisor(divs[b]), rng)
            if got is None:
                fails += 1
            else:
                for hmode in how:
                    modes[hmode] = modes.get(hmode, 0) + 1
                if got != _f4(want):
                    mism += 1
    out["e2"] = {"mismatches": mism, "checks": 256,
                 "failures": fails, "eval_modes": modes,
                 "seconds": round(time.time() - t0s, 1)}
    # Higher m: bilinearity, alternation, root-of-unity
    # order, descent to e_2, all over Fp4, plus value
    # cross-checks against the Fp2 Miller.
    higher = {}
    for a in (2, 3, 4):
        m = 2 ** a
        t1 = time.time()
        bil_mism = 0
        alt_mism = 0
        rou_mism = 0
        desc_mism = 0
        cross_mism = 0
        cross_fails = 0
        modes = {}
        for _ in range(16):
            D1 = _exact_order_divisor(h0, a, 484034768, rng)
            D2 = _exact_order_divisor(h0, a, 484034768, rng)
            D3 = _exact_order_divisor(h0, a, 484034768, rng)
            S = _cantor_add(h0, D1, D2)
            eS, hS = _q_weil_genus2(h04, m, _q_embed_divisor(S),
                                    _q_embed_divisor(D3), rng)
            e1, h1 = _q_weil_genus2(h04, m, _q_embed_divisor(D1),
                                    _q_embed_divisor(D3), rng)
            e2, h2 = _q_weil_genus2(h04, m, _q_embed_divisor(D2),
                                    _q_embed_divisor(D3), rng)
            for hmode in hS + h1 + h2:
                modes[hmode] = modes.get(hmode, 0) + 1
            if None in (eS, e1, e2):
                bil_mism += 1
            elif eS != _f4mul(e1, e2):
                bil_mism += 1
            if e1 is not None:
                if _f4_root_order(e1, m) is None:
                    rou_mism += 1
                e11, _ = _q_weil_genus2(h04, m,
                                        _q_embed_divisor(D1),
                                        _q_embed_divisor(D1), rng)
                if e11 is None or e11 != F4ONE:
                    alt_mism += 1
                # Descent: e_m^(m/2) == e_2([m/2]D1, [m/2]D3).
                D1h = _cantor_mul(h0, m // 2, D1)
                D3h = _cantor_mul(h0, m // 2, D3)
                e2v, _ = _q_weil_genus2(
                    h04, 2, _q_embed_divisor(D1h),
                    _q_embed_divisor(D3h), rng)
                cur = e1
                for _ in range(a - 1):
                    cur = _f4mul(cur, cur)
                if e2v is None or cur != e2v:
                    desc_mism += 1
                # Value cross-check against the Fp2 Miller.
                want, _ = _weil_genus2(h0, m, D1, D3, rng)
                if want is None:
                    cross_fails += 1
                elif e1 != _f4(want):
                    cross_mism += 1
        higher[str(a)] = {
            "m": m,
            "bilinearity_mismatches": bil_mism,
            "bilinearity_checks": 16,
            "alternation_mismatches": alt_mism,
            "alternation_checks": 16,
            "root_of_unity_mismatches": rou_mism,
            "root_of_unity_checks": 16,
            "descent_to_e2_mismatches": desc_mism,
            "descent_to_e2_checks": 16,
            "cross_check_fp2_mismatches": cross_mism,
            "cross_check_fp2_failures": cross_fails,
            "cross_check_fp2_checks": 16,
            "eval_modes": modes,
            "seconds": round(time.time() - t1, 1),
        }
    out["higher"] = higher
    # m = 32 value cross-checks on a = 5 divisors.
    t1 = time.time()
    cross_mism = 0
    cross_fails = 0
    for _ in range(4):
        D1 = _build_fp2_divisor(h0, 5, n2_odd, rng)
        D2 = _build_fp2_divisor(h0, 5, n2_odd, rng)
        if D1 is None or D2 is None:
            cross_fails += 1
            continue
        got, _ = _q_weil_genus2(h04, 32, _q_embed_divisor(D1),
                                _q_embed_divisor(D2), rng)
        want, _ = _weil_genus2(h0, 32, D1, D2, rng)
        if got is None or want is None:
            cross_fails += 1
        elif got != _f4(want):
            cross_mism += 1
    out["m32_cross_check"] = {
        "mismatches": cross_mism, "failures": cross_fails,
        "checks": 4, "seconds": round(time.time() - t1, 1),
    }
    return out


# ------------------------------------------------------------------
# demo
# ------------------------------------------------------------------

def sidh_richelot_fp4_lift_demo():
    """Staged demo: loads the staged validation numbers, the
    Round 165 staged JSON, the twist staged JSON and the
    composed staged JSON (repo-local files only), re-runs a
    small live subset of every check, and asserts the staged
    values match. All comparisons are integer, Fp2 or Fp4
    equality; no computed float is ever compared with ==
    (elapsed seconds are reported with round() only). The
    demo runs in about 46 s locally (measured); allow
    180 s."""
    t_start = time.time()
    staged = _load_json("sidh_richelot_fp4_lift_staged.json")
    staged165 = _load_json(
        "../round_165/sidh_richelot_direct_lift_miller_staged.json")
    twist = _load_json(
        "../sidh_richelot_scalar_twist_staged.json")
    composed = load_staged_data()
    assert composed is not None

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
    assert reg == staged165["regression"]

    # Fp4 sanity: D4 is a non-square in Fp2, sqrt works on
    # squares, field axioms hold on random triples.
    assert _f2sqrt(D4) is None
    assert staged["fp4"]["D_is_nonsquare"] is True
    rng0 = random.Random(16600)
    sq_ok = 0
    for _ in range(20):
        x = ((rng0.randrange(P), rng0.randrange(P)),
             (rng0.randrange(P), rng0.randrange(P)))
        r = _f4sqrt(_f4sq(x))
        assert r is not None and _f4sq(r) == _f4sq(x)
        sq_ok += 1
    ax_bad = 0
    for _ in range(5):
        xs = [((rng0.randrange(P), rng0.randrange(P)),
               (rng0.randrange(P), rng0.randrange(P)))
              for _ in range(3)]
        x, y, z = xs
        if _f4mul(_f4add(x, y), z) != _f4add(_f4mul(x, z),
                                            _f4mul(y, z)):
            ax_bad += 1
        if x != F4ZERO and _f4mul(x, _f4inv(x)) != F4ONE:
            ax_bad += 1
    assert ax_bad == 0

    # Miller e_2 over Fp4 on a live subset of the 256 pairs
    rng, roots_list0, chain0, public = _setup_sidh()
    roots0 = public["roots0"]
    h0, t0 = _quintic_model(roots0)
    h04 = _q_embed_poly(h0)
    rng3 = random.Random(16603)
    divs = {pr: _pair_divisor(t0, *pr) for pr in _PAIRS[1:]}
    divs[None] = IDENT
    subset = [(a, b) for a in _PAIRS[:4] for b in _PAIRS[:4]]
    mism = 0
    for a, b in subset:
        want = _weil_pairing_j2(a, b, t0, h0)
        got, _ = _q_weil_genus2(h04, 2, _q_embed_divisor(divs[a]),
                                _q_embed_divisor(divs[b]), rng3)
        assert got is not None
        if got != _f4(want):
            mism += 1
    assert mism == 0
    assert staged["miller_fp4_validation"]["e2"]["mismatches"] == 0
    assert staged["miller_fp4_validation"]["e2"]["checks"] == 256

    # one live higher-torsion check (a = 4, bilinearity)
    rng4 = random.Random(16610)
    D1 = _exact_order_divisor(h0, 4, 484034768, rng4)
    D2 = _exact_order_divisor(h0, 4, 484034768, rng4)
    D3 = _exact_order_divisor(h0, 4, 484034768, rng4)
    S = _cantor_add(h0, D1, D2)
    eS, _ = _q_weil_genus2(h04, 16, _q_embed_divisor(S),
                           _q_embed_divisor(D3), rng4)
    e1, _ = _q_weil_genus2(h04, 16, _q_embed_divisor(D1),
                           _q_embed_divisor(D3), rng4)
    e2, _ = _q_weil_genus2(h04, 16, _q_embed_divisor(D2),
                           _q_embed_divisor(D3), rng4)
    assert eS is not None and e1 is not None and e2 is not None
    assert eS == _f4mul(e1, e2)
    assert staged["miller_fp4_validation"]["higher"]["4"][
        "bilinearity_mismatches"] == 0

    # one live Fp4 chain row (a = 5, j = 2)
    chain, roots_list, nodes = _find_bracket_chain(roots0)
    n2 = twist["curves"][0]["jacobian_order_fp2"]
    n2_odd = _odd_part(n2)
    rows_live, stats_live = _fp4_chain_completion(
        composed, roots_list, n2_odd, seed=16650, samples=1,
        jmax=2)
    row2 = [r for r in rows_live if r["j"] == 2]
    assert len(row2) == 1
    assert row2[0]["match_up_to_inverse"] is True
    assert row2[0]["measured_order"] == 4
    assert row2[0]["predicted_order"] == 4
    assert stats_live["recovery_failures"] == 0
    adj = staged["chain_completion"]
    assert adj["all_match_up_to_inverse"] is True
    assert adj["rows_total"] == 9
    assert adj["recovery_failures"] == 0

    # Fp4 point-count test (all 10 splits, live)
    roots8 = [(r, 0) for r in twist["endpoint_fp_roots"]]
    counts = _fp4_point_count_test(roots8)
    assert counts["jacobian_fp4"] == staged[
        "fp4_point_count"]["jacobian_order_fp4_c8"]
    assert counts["jacobian_fp4"] == counts[
        "jacobian_fp4_via_twist"]
    assert counts["jacobian_fp"] == staged[
        "fp4_point_count"]["jacobian_order_fp_c8"]
    assert counts["jacobian_fp2"] == staged[
        "fp4_point_count"]["jacobian_order_fp2_c8"]
    assert counts["split_fp4_products"] == staged[
        "fp4_point_count"]["split_fp4_products"]
    assert counts["any_split_fp4_match"] is False
    assert counts["distinct_split_fp4_products"] == 10

    # Mobius involution search over Fp4 (all 10 splits, live)
    inv = _f4_involution_search(roots8)
    assert inv == []
    assert staged["involutions_fp4"] == []

    return {
        "module": "sidh_richelot_fp4_lift",
        "round": 166,
        "regression": reg,
        "fp4": {
            "construction": staged["fp4"]["construction"],
            "D": staged["fp4"]["D"],
            "D_is_nonsquare": True,
            "sqrt_on_squares_live": sq_ok,
            "field_axiom_mismatches_live": ax_bad,
        },
        "miller_fp4_e2_live_subset": {
            "pairs": len(subset), "mismatches": mism},
        "miller_fp4_validation": staged["miller_fp4_validation"],
        "chain_completion": adj,
        "chain_live_row_j2": row2[0],
        "fp4_point_count": staged["fp4_point_count"],
        "fp4_point_count_live": counts,
        "involutions_fp4": inv,
        "fp4_conclusion": (
            "no isogeny over Fp4 exists between J(C8) and any "
            "of the 10 split products (0 of 10 Fp4 point "
            "counts match); no Mobius involution exists over "
            "Fp4 either (0 found over all 10 splits x 720 "
            "permutations)"),
        "adjunction_conclusion": (
            "with Fp4 recovery the a = 5 chains complete to "
            "j = 2 and j = 3, and the adjunction "
            "e(Phi_j(P), Phi_j(Q)) = e(P, [2^j] Q) holds on "
            "all 9 rows (3 samples x j = 1, 2, 3), with "
            "non-trivial measured values at j = 2 and j = 3"),
        "seconds": round(time.time() - t_start, 1),
    }
