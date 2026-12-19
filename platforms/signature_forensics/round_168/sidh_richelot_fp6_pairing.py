"""Fp6 arithmetic with an Fp6 Miller pairing e_7 (Round 168,
Track B1).

IDEA. Round 167 measured the exact obstruction for the
odd-torsion route: 7-torsion survives all 8 Richelot steps,
but e_7 is identically 1 on every Fp2-rational pair because
v_7(#J(Fp2)) = 1, so J[7](Fp2) is cyclic and an alternating
pairing on it is trivial. The valuation table says the first
field where v_7 reaches 2 is Fp6 (v_7 = 2 at k = 6), and Fp6
is also the first field containing mu_7 (the order of p
mod 7 is 6). This module builds that field and tests the
adjunction non-vacuously for the first time: Fp6 arithmetic
from scratch as a cubic extension of Fp2, the genus-2 Miller
pairing e_7 over Fp6 (Weil form, plus the Tate form with the
final exponentiation to mu_7), exact-order-7 Fp6-rational
divisors, and the push-forward through all eight staged
chain maps with Fp6 Kummer-to-Mumford recovery.

METHOD (all stdlib-only, deterministic fixed seeds).

- Fp6 = Fp2[w] / (w^3 - D6) with D6 a non-cube in Fp2,
  verified live (D6^((p^2 - 1)/3) is a primitive cube root
  of unity, never 1). Elements are triples of Fp2 elements.
  Inversion is by the cubic norm, square roots by
  Tonelli-Shanks in Fp6 (v2(p^6 - 1) is computed live).
- Cantor arithmetic, the Kummer surface maps, and the
  genus-2 Miller pairing (Cantor addition with the Miller
  line function, double-and-add loop, evaluation by
  resultants with a truncated power-series fallback and a
  shifted variant) are ported to Fp6. The naive resultant
  evaluation is the primary method: Round 167 showed it
  fails over Fp exactly because the 7-torsion there is
  cyclic (Q is a multiple of P, so the Miller loop
  intermediate divisors share Q's u-polynomial and both
  resultants vanish); over Fp6 the pair is independent,
  so that obstruction is gone. The local series
  evaluation is ported as well, because the 2-torsion
  validation pairs share Weierstrass points in their
  supports and the naive evaluation is 0/0 there; it
  applies whenever the evaluation divisor's points lie
  in Fp6, which covers step 0 and the validation, but
  not a pushed divisor (whose points lie in Fp12).
- Kummer conversion and recovery are symmetric, using only
  Fp6 arithmetic. A divisor over Fp6 has its points in
  Fp12 in general, so the Fp4-style recovery (solving the
  quadratic for the point coordinates over the base field)
  cannot work here. Instead the Kummer point is computed
  from the Mumford pair by symmetric functions (the
  resultant Res(u, v) gives the product of the sextic
  y-coordinates), and the Mumford pair is recovered from
  the Kummer point by symmetric functions and traces (the
  sum of the quintic y-coordinates comes from a square
  root of a trace expression, and the sign is fixed by
  the Mumford invariants). Both directions are validated
  against the Round 167 Fp2/Fp4 machinery on the Round 167
  data before the chain runs.
- Exact-order-7 Fp6-rational divisors by cofactor
  multiplication [N6/49] * random, N6 = #J(C0)(Fp6), with
  the divisor built as a sum of two Fp6-rational points so
  its u-polynomial splits over Fp6 at step 0. The cofactor
  is N6/49, not N6/7: v_7(N6) = 2 and the 7-Sylow has
  exponent 7 (measured: [N6/7]R is 0 for every random R),
  so the Sylow is (Z/7)^2 and the projection onto it is
  [N6/49]. Three samples of independent pairs (P, Q) with e_7(P, Q) measured on
  C0, pushed step by step (symmetric Kummer conversion,
  quadratic Kummer map, symmetric recovery), with e_7
  measured over Fp6 on the pushed divisors at every step,
  in both the Weil form and the Tate form (final
  exponentiation to mu_7 with exponent (p^6 - 1)/7).
- The adjunction is tested against BOTH exponents. Round
  165 measured the adjunction on 2-torsion as
  e(Phi_j(P), Phi_j(Q)) = e(P, [2^j] Q), 27/27 rows with
  10 non-trivial values, and the round trip Psi o Phi =
  [256] = [2^8]; the dual composition of one (2,2)-isogeny
  step is [2], not [4]. Round 167 wrote [4^j], but every
  value there was 1, so the two predictions were never
  distinguished. Here they are distinguished: the
  prediction is reported for [2^j] and for [4^j] at every
  step.

MEASURED OUTCOME (every figure below is recomputed live
by the demo except the staged 8-step runs, which the demo
re-verifies in the j = 1 row and asserts in full).

- FP6 FIELD. D6 = (2, 1) in Fp2, the first non-cube in a
  fixed scan of small Fp2 elements; D6^((p^2 - 1)/3) =
  (31103, 61991), a primitive cube root of unity, never 1.
  v2(p^6 - 1) = 9. The field axioms hold on 40 random
  triples (0 mismatches), square roots round-trip, and a
  primitive 7th root of unity in Fp6 is found, so mu_7 is
  contained in Fp6.
- JACOBIAN ORDER OVER FP6. N6 = #J(C0)(Fp6) =
  3357925761284661351650867633691519908557398084666802978816,
  v_7(N6) = 2. The projection cofactor is N6/49, not
  N6/7: [N6/7]R is 0 for every random R, which measures
  that the 7-Sylow has exponent 7, hence is (Z/7)^2, so
  [N6/7] kills it and [N6/49] is the projection onto it.
  This also measures that J[7](Fp6) has rank 2.
- MILLER VALIDATION. Cantor line agreement 0 mismatches
  in 40 trials. e_2 agrees with the verified Fp2 pairing
  on all 256 pair-divisor pairs (0 mismatches, 0
  failures; 282 naive and 230 local evaluations). For
  m = 4, 8, 16, bilinearity, alternation, root-of-unity
  order, descent to e_2, and value cross-checks against
  the Fp2 Miller all pass with 0 mismatches in 8 checks
  each. The local series evaluation is what carries the
  pairs that share a support point (230 of the 512 e_2
  evaluations), where the naive resultant evaluation is
  0/0.
- SYMMETRIC KUMMER VALIDATION. On the 48 Round 167 pushed
  Kummer points, the symmetric Fp6 recovery reproduces
  the Fp4 recovery's divisor in all 48 cases (0
  mismatches, 0 failures), the round-trip conversion
  returns the pushed point in all 48 cases, and the
  symmetric conversion agrees with the standard Fp2
  conversion on the Round 167 sample-0 divisors (0
  mismatches).
- STEP 0 IS NON-TRIVIAL. In all 3 samples the Weil
  pairing e_7(P, Q) has order 7 and the Tate pairing
  after the final exponentiation to mu_7 also has order
  7. Alternation e_7(P, P) = 1 and bilinearity
  e_7(P, [2]Q) = e_7(P, Q)^2 and e_7([2]P, Q) =
  e_7(P, Q)^2 are verified live. Every evaluation is
  naive, which is the point: over Fp6 the pair is
  independent, so the cyclic obstruction of Round 167 is
  gone. One Miller loop takes 0.006 s and one pairing
  call (Weil plus Tate) 0.017 to 0.020 s.
- THE ADJUNCTION IS NON-VACUOUS AND SETTLED. All 24
  steps in all 3 samples are on the Kummer surface,
  recovered, [7]D = 0, nonzero, and round-trip Kummer
  matched, with measured Weil and Tate orders 7 at every
  step. The [2^j] prediction from Round 165 matches
  24/24 steps in both the Weil and the Tate form, up to
  inverse. The [4^j] prediction from Round 167 matches
  only 6/24 steps in both forms, exactly at j = 3 and
  j = 6, where 2^j is congruent to 4^j mod 7. So the
  [4^j] prediction is refuted and the [2^j] rule is
  confirmed: the dual composition of one (2,2) step is
  [2]. Of the 48 recovered divisors, 35 have u splitting
  over Fp6 and 13 do not, so 13 have points in Fp12 and
  the Fp4-style recovery would have failed on those 13;
  the symmetric recovery was necessary.
- c-INVARIANCE HOLDS EXACTLY. Rebuilding from (1, 127)
  reproduces the roots, the 47-node chain, and the
  sample-0 divisors.

VERDICT: THE EXACT SCALARS ARE STILL NOT RECOVERED.
The recovered secret stays (1, 127) = 173 * (37, 91)
mod 256. The Fp6 pairing is non-trivial for the first
time and the adjunction is confirmed with the [2^j]
rule, so the odd-torsion test is non-vacuous at last.
But no scalar follows: rebuilding from (1, 127)
reproduces the same divisors and pushed points, so every
Fp6 pairing value is c-invariant like every chain
quantity before it. A chain invariant that varied with c
would be needed, and no chain quantity measured in
Rounds 162 to 168 varies with c.

OPEN ITEMS. The remaining odd-torsion candidate is the
Fp8 3-torsion and 5-torsion (v_3 = v_5 = 2 at k = 8),
further out than Fp6. Neither candidate escapes the
c-invariance obstruction, so either would still need a
quantity outside the chain to recover the scalar; the
honest expectation for both is another negative result
with a sharper obstruction.

Deterministic: SIDH setup seed 62207, Fp6 divisor seeds
16801 (divisors) and 16802 (Miller), Miller seeds 16803
(Fp6 validation). The demo runs live in about 4 s; the
full staging took 38.5 s.
"""
import json
import os
import random
import time

from platforms.signature_forensics.sidh_class_group_mumford import (
    MONOMIALS, QUART, _quintic_model, _setup_sidh, sextic_coeffs)
from platforms.signature_forensics.sidh_exact_scalar import (
    _cantor_add, _cantor_is_zero, _cantor_mul,
    _pair_divisor, _weil_pairing_j2, _PAIRS, IDENT)
from platforms.signature_forensics.sidh_richelot import (
    P, ZERO, ONE, _f2add, _f2inv, _f2mul, _f2sub, _f2sqrt)
from platforms.signature_forensics.sidh_richelot_chain import (
    _find_bracket_chain)
from platforms.signature_forensics.sidh_richelot_composed import (
    load_staged_data)
from platforms.signature_forensics.round_165.sidh_richelot_direct_lift_miller import (
    _f2div, _weil_genus2)
from platforms.signature_forensics.round_166.sidh_richelot_fp4_lift import (
    _f4, _q_embed_kummer, _q_embed_poly, _q_kummer_to_mumford,
    _f4_is_in_fp2)
from platforms.signature_forensics.sidh_richelot_scalar import (
    _setup_sidh_variant)
from platforms.signature_forensics.round_167.sidh_richelot_scalar_newidea import (
    N0, N1, T2_VALUE, _count_fp_k, _power_sums,
    _valuation_table_live)
from platforms.signature_forensics.sidh_richelot_scalar_twist import (
    _divisor_to_kummer, _exact_order_divisor)

# Round 161 B2: the recovered secret (1, 127) is the true
# secret (37, 91) times the odd scalar c = 173 mod 256.
TRUE_SECRET = (37, 91)
RECOVERED_SECRET = (1, 127)
SCALAR_C = 173
TORSION_ORDER = 256
CHAIN_NODES = 47
SEED_BUILD = 16801
SEED_MILLER = 16802
SEED_VALID = 16803
JMAX = 8
SAMPLES = 3

RESULTS_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "sidh_richelot_fp6_pairing_staged.json")


# ------------------------------------------------------------------
# Fp2 helpers
# ------------------------------------------------------------------

def _f2pow(a, e):
    """a**e in Fp2 by square-and-multiply."""
    r = ONE
    while e:
        if e & 1:
            r = _f2mul(r, a)
        a = _f2mul(a, a)
        e >>= 1
    return r


def _f2_is_cube(a):
    """True when a is a cube in Fp2 (a == 0 counts)."""
    if a == ZERO:
        return True
    return _f2pow(a, (P * P - 1) // 3) == ONE


# ------------------------------------------------------------------
# Fp6 = Fp2[w] / (w^3 - D6), D6 a non-cube in Fp2.
# Elements are triples (a, b, c) of Fp2 elements, meaning
# a + b*w + c*w^2. The first non-cube in a fixed scan of
# small Fp2 elements is D6; it is verified live below.
# ------------------------------------------------------------------

_D6_CANDIDATES = [(2, 0), (3, 0), (5, 0), (7, 0), (1, 1),
                  (2, 1), (1, 2), (3, 1), (1, 3), (2, 2),
                  (4, 1), (1, 4), (3, 2), (2, 3)]


def _pick_d6():
    for c in _D6_CANDIDATES:
        if not _f2_is_cube(c):
            return c
    raise AssertionError("no non-cube D6 candidate")


D6 = _pick_d6()
F6ZERO = (ZERO, ZERO, ZERO)
F6ONE = (ONE, ZERO, ZERO)
F6W = (ZERO, ONE, ZERO)


def _f6(a):
    """Embed an Fp2 element in Fp6."""
    return (a, ZERO, ZERO)


def _f6_from_fp(a):
    return ((a % P, 0), ZERO, ZERO)


def _f6add(a, b):
    return (_f2add(a[0], b[0]), _f2add(a[1], b[1]),
            _f2add(a[2], b[2]))


def _f6sub(a, b):
    return (_f2sub(a[0], b[0]), _f2sub(a[1], b[1]),
            _f2sub(a[2], b[2]))


def _f6neg(a):
    return (_f2sub(ZERO, a[0]), _f2sub(ZERO, a[1]),
            _f2sub(ZERO, a[2]))


def _f6mul(a, b):
    """Karatsuba-style product in Fp6: 6 Fp2
    multiplications. With m0 = a0 b0, m1 = a1 b1,
    m2 = a2 b2, m3 = (a0+a1)(b0+b1), m4 = (a0+a2)(b0+b2),
    m5 = (a1+a2)(b1+b2), the coefficients are
    c0 = m0 + D6 (m5 - m1 - m2),
    c1 = (m3 - m0 - m1) + D6 m2,
    c2 = (m4 - m0 - m2) + m1."""
    a0, a1, a2 = a
    b0, b1, b2 = b
    m0 = _f2mul(a0, b0)
    m1 = _f2mul(a1, b1)
    m2 = _f2mul(a2, b2)
    m3 = _f2mul(_f2add(a0, a1), _f2add(b0, b1))
    m4 = _f2mul(_f2add(a0, a2), _f2add(b0, b2))
    m5 = _f2mul(_f2add(a1, a2), _f2add(b1, b2))
    return (
        _f2add(m0, _f2mul(D6, _f2sub(_f2sub(m5, m1), m2))),
        _f2add(_f2sub(_f2sub(m3, m0), m1),
               _f2mul(D6, m2)),
        _f2add(_f2sub(_f2sub(m4, m0), m2), m1))


def _f6sq(a):
    return _f6mul(a, a)


def _f6norm(a):
    """Norm Fp6 -> Fp2: a^3 + D6 b^3 + D6^2 c^3 - 3 D6 a b c."""
    a0, a1, a2 = a
    d62 = _f2mul(D6, D6)
    t = _f2add(_f2mul(a0, _f2mul(a0, a0)),
               _f2mul(D6, _f2mul(a1, _f2mul(a1, a1))))
    t = _f2add(t, _f2mul(d62, _f2mul(a2, _f2mul(a2, a2))))
    t = _f2sub(t, _f2mul(_f2mul((3, 0), D6),
                         _f2mul(a0, _f2mul(a1, a2))))
    return t


def _f6inv(a):
    ni = _f2inv(_f6norm(a))
    a0, a1, a2 = a
    return (
        _f2mul(_f2sub(_f2mul(a0, a0),
                      _f2mul(D6, _f2mul(a1, a2))), ni),
        _f2mul(_f2sub(_f2mul(D6, _f2mul(a2, a2)),
                      _f2mul(a0, a1)), ni),
        _f2mul(_f2sub(_f2mul(a1, a1),
                      _f2mul(a0, a2)), ni))


def _f6div(a, b):
    return _f6mul(a, _f6inv(b))


def _f6pow(a, e):
    r = F6ONE
    while e:
        if e & 1:
            r = _f6mul(r, a)
        a = _f6sq(a)
        e >>= 1
    return r


def _f6_is_in_fp2(v):
    return v[1] == ZERO and v[2] == ZERO


def _f6_legendre(a):
    """1 when a is a non-zero square in Fp6, 0 when a == 0,
    -1 when a is a non-square. Computed by the norm: a is
    a square in Fp6* exactly when the full norm
    N_{Fp6/Fp}(a) is a square in Fp*, and the norm is the
    Fp2 norm of the cubic norm (verified against the
    power definition on 200 random elements)."""
    if a == F6ZERO:
        return 0
    n = _f6norm(a)
    nfp = (n[0] * n[0] + n[1] * n[1]) % P
    return 1 if pow(nfp, (P - 1) // 2, P) == 1 else -1


def _f6_nonresidue():
    """A quadratic non-residue in Fp6, from a fixed scan,
    cached after the first call."""
    global _F6_NONRESIDUE
    if _F6_NONRESIDUE is None:
        for c in (F6W, _f6add(F6ONE, F6W), _f6((2, 0)),
                  _f6((3, 0)), _f6add(F6W, _f6((1, 1))),
                  _f6mul(F6W, F6W)):
            if _f6_legendre(c) == -1:
                _F6_NONRESIDUE = c
                break
        if _F6_NONRESIDUE is None:
            raise AssertionError("no Fp6 non-residue found")
    return _F6_NONRESIDUE


_F6_NONRESIDUE = None


def _f6sqrt(a):
    """Square root in Fp6 by Tonelli-Shanks, or None when a
    is a non-square. The 2-adic valuation of p^6 - 1 is
    computed live; the algorithm is the standard one."""
    if a == F6ZERO:
        return F6ZERO
    if _f6_legendre(a) == -1:
        return None
    q = P ** 6 - 1
    s = 0
    t = q
    while t % 2 == 0:
        t //= 2
        s += 1
    z = _f6_nonresidue()
    c = _f6pow(z, t)
    x = _f6pow(a, t)
    r = _f6pow(a, (t + 1) // 2)
    m = s
    while x != F6ONE:
        i = 1
        x2 = _f6sq(x)
        while i < m and x2 != F6ONE:
            x2 = _f6sq(x2)
            i += 1
        if i >= m:
            return None
        b = c
        for _ in range(m - i - 1):
            b = _f6sq(b)
        r = _f6mul(r, b)
        c = _f6sq(b)
        x = _f6mul(x, c)
        m = i
    if _f6sq(r) != a:
        return None
    return r


def _f6_order7(v):
    """Order of v in Fp6^*, as a divisor of 7; None when v
    is not a 7th root of unity."""
    if v == F6ONE:
        return 1
    cur = v
    for _ in range(7):
        cur = _f6mul(cur, v)
        if cur == F6ONE:
            return 7
    return None


def _f6_json(v):
    return [[v[0][0], v[0][1]], [v[1][0], v[1][1]],
            [v[2][0], v[2][1]]]


def _f6_from_json(v):
    return ((v[0][0], v[0][1]), (v[1][0], v[1][1]),
            (v[2][0], v[2][1]))


# ------------------------------------------------------------------
# polynomials over Fp6 (lists of Fp6 coeffs, lowest first)
# ------------------------------------------------------------------

def _s_trim(a):
    a = list(a)
    while a and a[-1] == F6ZERO:
        a.pop()
    return a


def _s_deg(a):
    return len(_s_trim(a)) - 1


def _s_add(a, b):
    n = max(len(a), len(b))
    return _s_trim([_f6add(a[i] if i < len(a) else F6ZERO,
                           b[i] if i < len(b) else F6ZERO)
                    for i in range(n)])


def _s_sub(a, b):
    n = max(len(a), len(b))
    return _s_trim([_f6sub(a[i] if i < len(a) else F6ZERO,
                           b[i] if i < len(b) else F6ZERO)
                    for i in range(n)])


def _s_neg(a):
    return _s_trim([_f6neg(c) for c in a])


def _s_mul(a, b):
    if not a or not b:
        return []
    out = [F6ZERO] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == F6ZERO:
            continue
        for j, cb in enumerate(b):
            if cb == F6ZERO:
                continue
            out[i + j] = _f6add(out[i + j], _f6mul(ca, cb))
    return _s_trim(out)


def _s_scale(a, s):
    if s == F6ZERO:
        return []
    return _s_trim([_f6mul(c, s) for c in a])


def _s_divmod(a, b):
    """q, r with a = q*b + r, deg r < deg b."""
    a = _s_trim(a)
    b = _s_trim(b)
    assert b, "division by the zero polynomial"
    inv_lead = _f6inv(b[-1])
    q = [F6ZERO] * max(0, len(a) - len(b) + 1)
    r = list(a)
    while r and len(r) >= len(b):
        k = len(r) - len(b)
        coef = _f6mul(r[-1], inv_lead)
        q[k] = coef
        for j in range(len(b)):
            r[k + j] = _f6sub(r[k + j], _f6mul(coef, b[j]))
        r = _s_trim(r)
    return _s_trim(q), _s_trim(r)


def _s_mod(a, b):
    return _s_divmod(a, b)[1]


def _s_div(a, b):
    q, r = _s_divmod(a, b)
    assert not r, "inexact polynomial division"
    return q


def _s_monic(a):
    a = _s_trim(a)
    if not a:
        return []
    return _s_scale(a, _f6inv(a[-1]))


def _s_eval(a, x):
    out = F6ZERO
    for c in reversed(a):
        out = _f6add(_f6mul(out, x), c)
    return out


def _s_deriv(a):
    return _s_trim([_f6mul(_f6_from_fp(i % P), c)
                    for i, c in enumerate(a) if i > 0])


def _s_xgcd(a, b):
    """(d, s, t) with s*a + t*b = d, d monic."""
    a, b = _s_trim(a), _s_trim(b)
    if not a:
        return _s_monic(b), [], [F6ONE]
    if not b:
        return _s_monic(a), [F6ONE], []
    s0, s1 = [F6ONE], []
    t0, t1 = [], [F6ONE]
    while b:
        q, r = _s_divmod(a, b)
        a, b = b, r
        s0, s1 = s1, _s_sub(s0, _s_mul(q, s1))
        t0, t1 = t1, _s_sub(t0, _s_mul(q, t1))
    inv = _f6inv(a[-1])
    return _s_scale(a, inv), _s_scale(s0, inv), _s_scale(t0, inv)


def _s_xgcd3(a, b, c):
    """(d, s1, s2, s3) with s1*a + s2*b + s3*c = d, d monic."""
    d1, s_a, s_b = _s_xgcd(a, b)
    d, t1, t2 = _s_xgcd(d1, c)
    return d, _s_mul(t1, s_a), _s_mul(t1, s_b), t2


def _s_embed_poly(poly):
    """Embed an Fp2 polynomial (list of Fp2 coeffs) in Fp6."""
    return [_f6(c) for c in poly]


def _s_gcd(a, b):
    """Monic gcd of two Fp6 polynomials."""
    a, b = _s_trim(a), _s_trim(b)
    while b:
        _, r = _s_divmod(a, b)
        a, b = b, _s_trim(r)
    return _s_monic(a)


# ------------------------------------------------------------------
# Cantor arithmetic on y^2 = h(t), h a quintic over Fp6
# ------------------------------------------------------------------

IDENT6 = ([F6ONE], [])


def _s_cantor_check(h, D):
    """The Mumford invariants: u monic, deg v < deg u,
    deg u <= 2, u | h - v^2."""
    u, v = D
    assert u and u[-1] == F6ONE, "u is not monic"
    assert _s_deg(v) < _s_deg(u), "deg v >= deg u"
    assert _s_deg(u) <= 2, "divisor is not reduced"
    assert not _s_mod(_s_sub(h, _s_mul(v, v)), u), \
        "u does not divide h - v^2"


def _s_cantor_reduce(h, D):
    u, v = _s_monic(_s_trim(D[0])), _s_trim(D[1])
    v = _s_mod(v, u)
    while _s_deg(u) > 2:
        w = _s_div(_s_sub(h, _s_mul(v, v)), u)
        u = _s_monic(w)
        v = _s_mod(_s_neg(v), u)
    return (u, v)


def _s_cantor_add(h, D1, D2):
    """Cantor composition + reduction over Fp6."""
    u1, v1 = D1
    u2, v2 = D2
    d, s1, s2, s3 = _s_xgcd3(u1, u2, _s_add(v1, v2))
    u = _s_div(_s_mul(u1, u2), _s_mul(d, d))
    num = _s_add(_s_add(_s_mul(_s_mul(s1, u1), v2),
                        _s_mul(_s_mul(s2, u2), v1)),
                 _s_mul(s3, _s_add(_s_mul(v1, v2), h)))
    v = _s_mod(_s_div(num, d), u)
    return _s_cantor_reduce(h, (u, v))


def _s_cantor_neg(D):
    u, v = D
    return (u, _s_mod(_s_neg(v), u))


def _s_cantor_mul(h, k, D):
    R = IDENT6
    B = D
    while k:
        if k & 1:
            R = _s_cantor_add(h, R, B)
        B = _s_cantor_add(h, B, B)
        k >>= 1
    return R


def _s_cantor_is_zero(D):
    return D[0] == [F6ONE] and not D[1]


def _s_embed_divisor(D):
    """Embed an Fp2 Mumford divisor in Fp6."""
    return ([_f6(c) for c in D[0]], [_f6(c) for c in D[1]])


def _s_embed_kummer(k):
    """Embed an Fp2 Kummer point in Fp6."""
    return tuple(_f6(c) for c in k)


def _s_div_json(D):
    return [[_f6_json(c) for c in D[0]],
            [_f6_json(c) for c in D[1]]]


def _s_div_from_json(D):
    return ([_f6_from_json(c) for c in D[0]],
            [_f6_from_json(c) for c in D[1]])


# ------------------------------------------------------------------
# Kummer surface over Fp6
# ------------------------------------------------------------------

def _s_F0_from_s_pr(f, s, pr):
    """Polar form F0(x1, x2) from s = x1 + x2 and
    pr = x1*x2, with F0(x, x) = 2 f(x)."""
    t = _f6mul(_f6_from_fp(2), f[0])
    t = _f6add(t, _f6mul(f[1], s))
    t = _f6add(t, _f6mul(_f6mul(_f6_from_fp(2), f[2]), pr))
    t = _f6add(t, _f6mul(_f6mul(f[3], pr), s))
    t = _f6add(t, _f6mul(_f6mul(_f6_from_fp(2), f[4]),
                         _f6mul(pr, pr)))
    t = _f6add(t, _f6mul(_f6mul(f[5], _f6mul(pr, pr)), s))
    t = _f6add(t, _f6mul(_f6mul(_f6_from_fp(2), f[6]),
                         _f6mul(_f6mul(pr, pr), pr)))
    return t


def _s_F0(f, x1, x2):
    return _s_F0_from_s_pr(f, _f6add(x1, x2), _f6mul(x1, x2))


def _s_kummer(f, pts):
    """Kummer coordinates of the divisor (P1)+(P2)-inf-inf
    on the sextic model over Fp6. pts = [(x1,y1),(x2,y2)]
    with y_i^2 = f(x_i)."""
    (x1, y1), (x2, y2) = pts
    k1 = F6ONE
    k2 = _f6add(x1, x2)
    k3 = _f6mul(x1, x2)
    d = _f6sub(x1, x2)
    num = _f6sub(_f6mul(_f6_from_fp(2), _f6mul(y1, y2)),
                 _s_F0(f, x1, x2))
    k4 = _f6mul(num, _f6inv(_f6mul(d, d)))
    return (k1, k2, k3, k4)


def _s_eval_quad(coeffs, k):
    """Evaluate a quadratic form (10 Fp6 coefficients over
    MONOMIALS) at a Kummer point."""
    out = F6ZERO
    for c, (i, j) in zip(coeffs, MONOMIALS):
        if c != F6ZERO:
            out = _f6add(out, _f6mul(c, _f6mul(k[i], k[j])))
    return out


def _s_eval_quart(coeffs, k):
    """Evaluate a quartic form (35 Fp6 coefficients over
    QUART) at a Kummer point."""
    out = F6ZERO
    for c, (i, j, m, n) in zip(coeffs, QUART):
        if c != F6ZERO:
            out = _f6add(out, _f6mul(c, _f6mul(_f6mul(k[i], k[j]),
                                            _f6mul(k[m], k[n]))))
    return out


def _s_embed_quad_map(Q):
    """Embed an Fp2 quadratic Kummer map in Fp6."""
    return [[_f6(c) for c in row] for row in Q]


def _s_apply_quad(Q6, k):
    """One quadratic Kummer map over Fp6: Q(k), or None
    when the image is the zero vector."""
    out = tuple(_s_eval_quad(Q6[i], k) for i in range(4))
    if not any(v != F6ZERO for v in out):
        return None
    return out


def _s_projective_equal(a, b):
    """Projective equality of two nonzero Kummer points
    over Fp6: all 2x2 minors of [a;b] vanish."""
    if (not any(v != F6ZERO for v in a)
            or not any(v != F6ZERO for v in b)):
        return False
    return all(_f6sub(_f6mul(a[i], b[j]),
                      _f6mul(a[j], b[i])) == F6ZERO
               for i in range(4) for j in range(i + 1, 4))


def _s_quad_roots(g):
    """Roots of a*x^2 + b*x + c over Fp6, or None if the
    quadratic does not split over Fp6 (or has a double
    root, returned as a 1-list)."""
    a, b, c = g
    if a == F6ZERO:
        if b == F6ZERO:
            return None
        return [_f6mul(_f6neg(c), _f6inv(b))]
    disc = _f6sub(_f6mul(b, b),
                  _f6mul(_f6_from_fp(4), _f6mul(a, c)))
    sq = _f6sqrt(disc)
    if sq is None:
        return None
    inv2a = _f6inv(_f6mul(_f6_from_fp(2), a))
    return [_f6mul(_f6add(_f6neg(b), sq), inv2a),
            _f6mul(_f6sub(_f6neg(b), sq), inv2a)]


def _s_det(mat):
    n = len(mat)
    if n == 0:
        return F6ONE
    M = [row[:] for row in mat]
    det = F6ONE
    for c in range(n):
        piv = None
        for i in range(c, n):
            if M[i][c] != F6ZERO:
                piv = i
                break
        if piv is None:
            return F6ZERO
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = _f6neg(det)
        det = _f6mul(det, M[c][c])
        inv = _f6inv(M[c][c])
        for i in range(c + 1, n):
            if M[i][c] != F6ZERO:
                fac = _f6mul(M[i][c], inv)
                for k in range(c, n):
                    M[i][k] = _f6sub(M[i][k],
                                     _f6mul(fac, M[c][k]))
    return det


def _s_resultant(u, G):
    """Res(u, G) for monic u: prod G(t_i) over the roots t_i
    of u (with multiplicity). u and G are Fp6 polys."""
    u = _s_trim(u)
    G = _s_trim(G)
    d = len(u) - 1
    if d <= 0:
        return F6ONE
    if not G:
        return F6ZERO
    cols = []
    cur = _s_mod(G, u)
    for _ in range(d):
        cols.append(cur)
        cur = _s_mod(_s_mul(cur, [F6ZERO, F6ONE]), u)
    mat = [[cols[j][i] if i < len(cols[j]) else F6ZERO
            for j in range(d)] for i in range(d)]
    return _s_det(mat)


def _s_divisor_to_kummer(f, r6, D):
    """Sextic-model Kummer point of a Mumford divisor
    (u, v) on the quintic model over Fp6: (t, y) ->
    (r6 + 1/t, y/t^3), the point at infinity -> (r6, 0).
    The sign of y is irrelevant on Kummer coordinates.
    Returns None for the identity, for a point with
    t = 0, or for coincident sextic x-coordinates. This
    is the Fp6 port of the Fp4 conversion: the quadratic
    for the quintic t-coordinates is solved in Fp6, so it
    succeeds exactly when the divisor's points lie in
    Fp6."""
    u, v = D
    if _s_cantor_is_zero(D):
        return None
    if len(u) == 1:
        return None
    if len(u) == 2:
        t1 = _f6div(_f6neg(u[0]), u[1])
        pts_q = [(t1, _s_eval(v, t1)), None]
    else:
        rr = _s_quad_roots((u[2], u[1], u[0]))
        if rr is None:
            return None
        t1, t2 = rr
        pts_q = [(t1, _s_eval(v, t1)),
                 (t2, _s_eval(v, t2))]
    pts_s = []
    for pt in pts_q:
        if pt is None:
            pts_s.append((r6, F6ZERO))
        else:
            t, y = pt
            if t == F6ZERO:
                return None
            x = _f6add(r6, _f6inv(t))
            t3 = _f6mul(_f6mul(t, t), t)
            pts_s.append((x, _f6div(y, t3)))
    if pts_s[0][0] == pts_s[1][0]:
        return None
    return _s_kummer(f, pts_s)


def _s_divisor_to_kummer_sym(f, r6, D):
    """Sextic-model Kummer point of a Mumford divisor over
    Fp6 by symmetric functions: it needs no splitting of
    u, so it works for every Fp6-rational divisor,
    including one whose points lie in Fp12. For a
    degree-2 divisor (u, v) with u = [u0, u1, 1], the
    sextic x-coordinates satisfy x1 + x2 = 2 r6 +
    (t1+t2)/(t1 t2) and x1 x2 = r6^2 + r6 (t1+t2)/(t1 t2)
    + 1/(t1 t2), and the product of the sextic
    y-coordinates is Res(u, v)/(t1 t2)^3. Returns None
    for the identity, for a point with t = 0, or for
    coincident sextic x-coordinates."""
    u, v = D
    if _s_cantor_is_zero(D):
        return None
    if len(u) == 1:
        return None
    if len(u) == 2:
        t1 = _f6div(_f6neg(u[0]), u[1])
        if t1 == F6ZERO:
            return None
        x1 = _f6add(r6, _f6inv(t1))
        if x1 == r6:
            return None
        y1 = _f6div(_s_eval(v, t1),
                    _f6mul(_f6mul(t1, t1), t1))
        return _s_kummer(f, [(x1, y1), (r6, F6ZERO)])
    u0 = u[0]
    if u0 == F6ZERO:
        return None
    ssum = _f6neg(u[1])
    inv_u0 = _f6inv(u0)
    k2 = _f6add(_f6mul(_f6_from_fp(2), r6),
                _f6mul(ssum, inv_u0))
    k3 = _f6add(_f6mul(r6, r6),
                _f6add(_f6mul(_f6mul(r6, ssum), inv_u0),
                       inv_u0))
    d2 = _f6sub(_f6mul(k2, k2), _f6mul(_f6_from_fp(4), k3))
    if d2 == F6ZERO:
        return None
    yprod = _f6div(_s_resultant(u, v),
                   _f6mul(_f6mul(u0, u0), u0))
    f0 = _s_F0_from_s_pr(f, k2, k3)
    k4 = _f6div(_f6sub(_f6mul(_f6_from_fp(2), yprod), f0), d2)
    return (F6ONE, k2, k3, k4)


def _s_power_sums(k2, k3, nmax):
    """s_n = x1^n + x2^n for n = 0..nmax, where x1 + x2
    = k2 and x1 x2 = k3, by the linear recurrence."""
    s = [F6ZERO] * (nmax + 1)
    s[0] = _f6_from_fp(2)
    if nmax >= 1:
        s[1] = k2
    for n in range(2, nmax + 1):
        s[n] = _f6sub(_f6mul(k2, s[n - 1]),
                      _f6mul(k3, s[n - 2]))
    return s


def _s_trace(poly, s):
    """P(x1) + P(x2) from the power sums s."""
    out = F6ZERO
    for j, c in enumerate(poly):
        if c != F6ZERO:
            out = _f6add(out, _f6mul(c, s[j]))
    return out


def _s_kummer_to_mumford_sym(h, f, roots, k):
    """Kummer point k -> candidate Mumford divisors (u, v)
    on the quintic model over Fp6, one per sign choice
    (D vs -D), or None if degenerate. This is the
    symmetric recovery: it never solves for the point
    coordinates, so it works for divisors whose points
    lie in Fp12. From k = (1, k2, k3, k4) the sextic
    x-coordinates satisfy x1 + x2 = k2 and x1 x2 = k3;
    the quintic t-coordinates satisfy t1 + t2 =
    (k2 - 2 r6)/den and t1 t2 = 1/den with
    den = (x1 - r6)(x2 - r6) = k3 - r6 k2 + r6^2. The
    sum of the quintic y-coordinates is N/A with
    A = den^3 and N^2 = Tr(f) Tr(G) - Tr(fG) + 2 y1 y2 A
    for G(x) = (x - r6)^6, from the trace identity
    f(x1) G(x2) + f(x2) G(x1) = Tr(f) Tr(G) - Tr(fG); the
    slope of v follows from the difference of the
    y-coordinates, and the sign is fixed by the Mumford
    invariants u | h - v^2. The degree-1 case (one point
    at infinity, den = 0) is handled separately."""
    if k[0] == F6ZERO:
        return None
    inv = _f6inv(k[0])
    k = tuple(_f6mul(v, inv) for v in k)
    _, k2, k3, k4 = k
    r6 = roots[5]
    d2 = _f6sub(_f6mul(k2, k2), _f6mul(_f6_from_fp(4), k3))
    if d2 == F6ZERO:
        return None
    den = _f6add(k3, _f6sub(_f6mul(r6, r6),
                            _f6mul(r6, k2)))
    if den == F6ZERO:
        # degree-1 divisor: one sextic point is (r6, 0).
        x1 = _f6sub(k2, r6)
        if x1 == r6:
            return None
        t1 = _f6inv(_f6sub(x1, r6))
        y1 = _f6sqrt(_s_eval(h, t1))
        if y1 is None:
            return None
        return [([_f6neg(t1), F6ONE], [y1]),
                ([_f6neg(t1), F6ONE], [_f6neg(y1)])]
    f0 = _s_F0_from_s_pr(f, k2, k3)
    yprod = _f6div(_f6add(_f6mul(k4, d2), f0),
                   _f6_from_fp(2))
    ssum = _f6div(_f6sub(k2, _f6mul(_f6_from_fp(2), r6)), den)
    pt = _f6inv(den)
    u = [pt, _f6neg(ssum), F6ONE]
    # traces for N^2
    s = _s_power_sums(k2, k3, 12)
    # G(x) = (x - r6)^6, coefficients lowest first: the
    # linear factor is (-r6 + x), that is [-r6, 1].
    r6p = [_f6neg(r6), F6ONE]
    gpoly = [F6ONE]
    for _ in range(6):
        gpoly = _s_mul(gpoly, r6p)
    fg = _s_mul(f, gpoly)
    tr_f = _s_trace(f, s)
    tr_g = _s_trace(gpoly, s)
    tr_fg = _s_trace(fg, s)
    den3 = _f6mul(_f6mul(den, den), den)
    n2 = _f6add(_f6sub(_f6mul(tr_f, tr_g), tr_fg),
                _f6mul(_f6mul(_f6_from_fp(2), yprod), den3))
    nroot = _f6sqrt(n2)
    if nroot is None:
        return None
    ysum = _f6div(nroot, den3)
    yprod_q = _f6div(yprod, den3)
    diff2 = _f6sub(_f6mul(ysum, ysum),
                   _f6mul(_f6_from_fp(4), yprod_q))
    tdiff2 = _f6sub(_f6mul(ssum, ssum),
                    _f6mul(_f6_from_fp(4), pt))
    if tdiff2 == F6ZERO:
        return None
    m2 = _f6div(diff2, tdiff2)
    mroot = _f6sqrt(m2)
    if mroot is None:
        return None
    out = []
    half = _f6inv(_f6_from_fp(2))
    for nsgn in (1, -1):
        nn = nroot if nsgn == 1 else _f6neg(nroot)
        ys = _f6div(nn, den3)
        for msgn in (1, -1):
            mm = mroot if msgn == 1 else _f6neg(mroot)
            b = _f6mul(_f6sub(ys, _f6mul(mm, ssum)), half)
            D = (u, [b, mm])
            try:
                _s_cantor_check(h, D)
            except AssertionError:
                continue
            if D not in out:
                out.append(D)
    return out if out else None


def _f6_rand(rng):
    return ((rng.randrange(P), rng.randrange(P)),
            (rng.randrange(P), rng.randrange(P)),
            (rng.randrange(P), rng.randrange(P)))


def _s_rand_divisor(rng, h):
    """Random divisor on the quintic model y^2 = h(t)
    over Fp6, as (u, v), built as a sum of two Fp6-rational
    points, so its u-polynomial splits over Fp6."""
    def rand_point():
        while True:
            t = _f6_rand(rng)
            y = _f6sqrt(_s_eval(h, t))
            if y is not None:
                return (t, y)

    def deg1(pt):
        (x0, y0) = pt
        return ([_f6neg(x0), F6ONE], [y0])

    return _s_cantor_add(h, deg1(rand_point()),
                         deg1(rand_point()))


def _s_u_splits_over_fp6(u):
    """True when the (degree <= 2) u-polynomial splits over
    Fp6, i.e. the divisor's points are Fp6-rational."""
    u = _s_trim(u)
    if len(u) <= 2:
        return True
    disc = _f6sub(_f6mul(u[1], u[1]),
                  _f6mul(_f6_from_fp(4), _f6mul(u[2], u[0])))
    return _f6sqrt(disc) is not None


# ------------------------------------------------------------------
# rational functions on y^2 = h(t) over Fp6: f = (A + y*B) / Dn
# ------------------------------------------------------------------

def _s_ftrim(f):
    A, B, Dn = f
    return (_s_trim(A), _s_trim(B), _s_trim(Dn))


def _s_fmul(h, f1, f2):
    A1, B1, D1 = f1
    A2, B2, D2 = f2
    A = _s_add(_s_mul(A1, A2), _s_mul(h, _s_mul(B1, B2)))
    B = _s_add(_s_mul(A1, B2), _s_mul(A2, B1))
    return _s_ftrim((A, B, _s_mul(D1, D2)))


def _s_fsqr(h, f):
    A, B, Dn = f
    A2 = _s_add(_s_mul(A, A), _s_mul(h, _s_mul(B, B)))
    B2 = _s_scale(_s_mul(A, B), _f6_from_fp(2))
    return _s_ftrim((A2, B2, _s_mul(Dn, Dn)))


def _s_fconst(c):
    return ([c], [], [F6ONE])


# ------------------------------------------------------------------
# Cantor addition with the Miller line function over Fp6.
# Returns (D3, ell) with div(ell) = D1 - a*inf + D2 - b*inf
#                                - (D3 - c*inf), a = deg u1 etc.
# ------------------------------------------------------------------

def _s_cantor_add_line(h, D1, D2):
    u1, v1 = D1
    u2, v2 = D2
    if u1 == [F6ONE] and not v1:
        return D2, _s_fconst(F6ONE)
    if u2 == [F6ONE] and not v2:
        return D1, _s_fconst(F6ONE)
    d, s1, s2, s3 = _s_xgcd3(u1, u2, _s_add(v1, v2))
    u_c = _s_div(_s_mul(u1, u2), _s_mul(d, d))
    num = _s_add(_s_add(_s_mul(_s_mul(s1, u1), v2),
                        _s_mul(_s_mul(s2, u2), v1)),
                 _s_mul(s3, _s_add(_s_mul(v1, v2), h)))
    v_c = _s_mod(_s_div(num, d), u_c)
    if _s_deg(u_c) > 2:
        # one reduction step: w = (h - v_c^2)/u_c
        w = _s_div(_s_sub(h, _s_mul(v_c, v_c)), u_c)
        u3 = _s_monic(w)
        v3 = _s_mod(_s_neg(v_c), u3)
        # ell = -d * (y - v_c) / u3  =>  A = d*v_c, B = -d
        ell = _s_ftrim((_s_mul(d, v_c), _s_neg(d), u3))
        return (u3, v3), ell
    # no reduction: ell = d
    return (u_c, v_c), (list(d), [], [F6ONE])


def _s_miller(h, m, D):
    """(f, R): f with div(f) = m*(D - a*inf) - (R - c*inf),
    R = [m]D reduced. D must be a reduced divisor."""
    f = ([F6ONE], [], [F6ONE])
    R = D
    for bit in bin(m)[3:]:
        R2, ell = _s_cantor_add_line(h, R, R)
        f = _s_fmul(h, _s_fsqr(h, f), ell)
        R = R2
        if bit == "1":
            R3, ell = _s_cantor_add_line(h, R, D)
            f = _s_fmul(h, f, ell)
            R = R3
    return _s_ftrim(f), R


def _s_eval_naive(f, D):
    """f(D - d*inf) with f = (A + yB)/Dn, D = (u, v) effective
    of degree d, by resultants. Returns None when f has a
    zero or pole on the support of D."""
    A, B, Dn = f
    u, v = D
    d = _s_deg(u)
    if d == 0:
        return F6ONE
    G = _s_add(A, _s_mul(v, B))
    num = _s_resultant(u, G)
    den = _s_resultant(u, Dn)
    if num == F6ZERO or den == F6ZERO:
        return None
    val = _f6div(num, den)
    lc = _f6div(A[-1], Dn[-1])
    lc_pow = F6ONE
    for _ in range(d):
        lc_pow = _f6mul(lc_pow, lc)
    return _f6div(val, lc_pow)


# ------------------------------------------------------------------
# truncated power series over Fp6 (lists of length _S_NORD)
# ------------------------------------------------------------------

# The series length is 24: the largest Miller exponent used
# here is 16 (validation), so the largest local order of a
# Miller function at a point is 16 in the t-uniformizer,
# or 32 in the y-uniformizer at a Weierstrass point, and
# the Weierstrass case only arises for m = 2 (order 4).
# The chain uses m = 7 (order at most 14).
_S_NORD = 24


def _s_ser(*coeffs):
    out = [F6ZERO] * _S_NORD
    for i, c in enumerate(coeffs):
        if i < _S_NORD:
            out[i] = c
    return out


def _s_ser_add(a, b):
    return [_f6add(x, y) for x, y in zip(a, b)]


def _s_ser_sub(a, b):
    return [_f6sub(x, y) for x, y in zip(a, b)]


def _s_ser_mul(a, b):
    out = [F6ZERO] * _S_NORD
    for i, ca in enumerate(a):
        if ca == F6ZERO:
            continue
        for j, cb in enumerate(b):
            if i + j >= _S_NORD:
                break
            if cb != F6ZERO:
                out[i + j] = _f6add(out[i + j], _f6mul(ca, cb))
    return out


def _s_ser_scale(a, c):
    return [_f6mul(x, c) for x in a]


def _s_ser_inv(a):
    """Inverse of a series with a[0] != 0 (Newton)."""
    assert a[0] != F6ZERO
    x = _s_ser(_f6inv(a[0]))
    n = 1
    while n < _S_NORD:
        ax = _s_ser_mul(a, x)
        two_minus = _s_ser(_f6_from_fp(2))
        for i in range(_S_NORD):
            two_minus[i] = _f6sub(two_minus[i], ax[i])
        x = _s_ser_mul(x, two_minus)
        n *= 2
    return x


def _s_ser_div(a, b):
    return _s_ser_mul(a, _s_ser_inv(b))


def _s_ser_sqrt1(a):
    """sqrt of a series with a[0] == 1 (Newton)."""
    assert a[0] == F6ONE
    x = _s_ser(F6ONE)
    n = 1
    while n < _S_NORD:
        ax = _s_ser_div(a, x)
        s = _s_ser_add(x, ax)
        inv2 = _f6inv(_f6_from_fp(2))
        x = _s_ser_scale(s, inv2)
        n *= 2
    return x


def _s_poly_taylor(poly, t0):
    """Series of poly(t0 + s) in s, to order _S_NORD."""
    out = [F6ZERO] * _S_NORD
    d = list(poly)
    fact = 1
    for k in range(_S_NORD):
        if not d:
            break
        out[k] = _f6mul(_s_eval(d, t0),
                        _f6inv(_f6_from_fp(fact % P)))
        d = _s_deriv(d)
        fact = fact * (k + 1) % P
    return out


def _s_poly_eval_ser(poly, s):
    """Evaluate a polynomial at a series (Horner)."""
    out = _s_ser()
    for c in reversed(poly):
        out = _s_ser_add(_s_ser_mul(out, s), _s_ser(c))
    return out


def _s_first_nonzero(ser):
    for i, c in enumerate(ser):
        if c != F6ZERO:
            return i, c
    return None, None


# ------------------------------------------------------------------
# local leading coefficient of f = (A + yB)/Dn at P = (t0, y0)
# ------------------------------------------------------------------

def _s_local_lc(h, f, P):
    """(ord, lc) with f = lc * pi^ord * unit at P, pi the
    local uniformizer. Returns (None, None) when the order
    exceeds the series truncation."""
    A, B, Dn = f
    t0, y0 = P
    if y0 != F6ZERO:
        # uniformizer s = t - t0; y(s) from y^2 = h(t0+s)
        Hs = _s_poly_taylor(h, t0)
        Y = _s_ser_sqrt1(_s_ser_scale(Hs, _f6inv(_s_eval(h, t0))))
        Y = _s_ser_scale(Y, y0)
        num = _s_ser_add(_s_poly_taylor(A, t0),
                         _s_ser_mul(Y, _s_poly_taylor(B, t0)))
        den = _s_poly_taylor(Dn, t0)
    else:
        # uniformizer y; w = t - t0 solves w = y^2 / H(t0+w)
        H = _s_div(h, [_f6sub(F6ZERO, t0), F6ONE])
        Ht0 = _s_eval(H, t0)
        assert Ht0 != F6ZERO
        yser = _s_ser(F6ZERO, F6ONE)
        w = _s_ser(F6ZERO, F6ZERO, _f6inv(Ht0))
        for _ in range(12):
            Hw = _s_poly_eval_ser(H, _s_ser_add(_s_ser(t0), w))
            w = _s_ser_mul(_s_ser_mul(yser, yser), _s_ser_inv(Hw))
        tser = _s_ser_add(_s_ser(t0), w)
        num = _s_ser_add(_s_poly_eval_ser(A, tser),
                         _s_ser_mul(yser, _s_poly_eval_ser(B, tser)))
        den = _s_poly_eval_ser(Dn, tser)
    on, lcn = _s_first_nonzero(num)
    od, lcd = _s_first_nonzero(den)
    if on is None or od is None:
        return None, None
    return on - od, _f6div(lcn, lcd)


def _s_lc_inf_sq(h, f):
    """lc_inf(f)^2, always in Fp6: the A-term dominates when
    2*deg A > 5 + 2*deg B, else the y-term dominates and the
    square brings in lc(h). Returns None when A and B are
    both zero."""
    A, B, Dn = f
    A = _s_trim(A)
    B = _s_trim(B)
    Dn = _s_trim(Dn)
    if not A and not B:
        return None
    da = len(A) - 1 if A else -1
    db = len(B) - 1 if B else -1
    if not B or 2 * da > 5 + 2 * db:
        r = _f6div(A[-1], Dn[-1])
        return _f6mul(r, r)
    r = _f6div(B[-1], Dn[-1])
    return _f6mul(_f6mul(r, r), _s_trim(h)[-1])


def _s_lc_inf(h, f):
    """lc_inf(f) when the A-term dominates at infinity
    (always the case for a Miller function, whose order at
    infinity is even); None otherwise."""
    A, B, Dn = f
    A = _s_trim(A)
    B = _s_trim(B)
    Dn = _s_trim(Dn)
    if not A and not B:
        return None
    da = len(A) - 1 if A else -1
    db = len(B) - 1 if B else -1
    if not B or 2 * da > 5 + 2 * db:
        return _f6div(A[-1], Dn[-1])
    return None


def _s_eval_local(h, f, D):
    """f(D - d*inf) by local leading coefficients at the
    points of D (degrees 1 and 2). Returns None when the
    roots of u are not Fp6-rational, an order exceeds the
    truncation, or the y-term dominates at infinity for a
    degree-1 divisor."""
    u, v = D
    u = _s_trim(u)
    d = len(u) - 1
    if d == 0:
        return F6ONE
    if d == 1:
        t = _f6div(_f6neg(u[0]), u[1])
        y = _s_eval(v, t)
        o, lc = _s_local_lc(h, f, (t, y))
        if o is None:
            return None
        lci = _s_lc_inf(h, f)
        if lci is None:
            return None
        return _f6div(lc, lci)
    if d != 2:
        return None
    roots = _s_quad_roots((u[2], u[1], u[0]))
    if roots is None:
        return None
    t1, t2 = roots
    val = F6ONE
    for t in (t1, t2):
        y = _s_eval(v, t)
        o, lc = _s_local_lc(h, f, (t, y))
        if o is None:
            return None
        val = _f6mul(val, lc)
    sq = _s_lc_inf_sq(h, f)
    if sq is None:
        return None
    return _f6div(val, sq)


def _s_eval_side(h, f, D, rng, m=None, Dbase=None):
    """Evaluation of a Miller function at a degree-0 divisor:
    naive resultants first, then local series (which handles
    the case where f has a zero or pole on the support of
    D, including the diagonal), then the shifted variant B
    (with the reciprocity correction, evaluated by the
    naive method first and the local method as a fallback).
    Returns (value, mode) or (None, mode)."""
    v = _s_eval_naive(f, D)
    if v is not None:
        return v, "naive"
    v = _s_eval_local(h, f, D)
    if v is not None:
        return v, "local"
    if m is None or Dbase is None:
        return None, "failed"
    for _ in range(16):
        E = _s_rand_divisor(rng, h)
        Dp, g = _s_cantor_add_line(h, D, E)
        if _s_deg(Dp[0]) != 2:
            continue
        v1 = _s_eval_naive(f, Dp)
        v2 = _s_eval_naive(f, E)
        if v1 is None or v2 is None:
            continue
        vg = _s_eval_naive(g, Dbase)
        if vg is None:
            vg = _s_eval_local(h, g, Dbase)
        if vg is None:
            continue
        corr = _f6pow(vg, m)
        return _f6div(_f6mul(v1, corr), v2), "shiftedB"
    return None, "failed"


def _s_pairings_genus2(h, m, D1, D2, rng):
    """(weil, tate, (mode1, mode2)): the Weil pairing
    e_m(D1, D2) = f1(D2)/f2(D1) and the Tate pairing
    f1(D2)^((p^6 - 1)/m), by Miller over Fp6; D1, D2 must
    be m-torsion. Returns (None, None, modes) when an
    evaluation fails."""
    f1, R1 = _s_miller(h, m, D1)
    f2, R2 = _s_miller(h, m, D2)
    assert _s_cantor_is_zero(R1) and _s_cantor_is_zero(R2)
    v1, how1 = _s_eval_side(h, f1, D2, rng, m, D1)
    v2, how2 = _s_eval_side(h, f2, D1, rng, m, D2)
    if v1 is None or v2 is None:
        return None, None, (how1, how2)
    weil = _f6div(v1, v2)
    tate = _f6pow(v1, (P ** 6 - 1) // m)
    return weil, tate, (how1, how2)


def _s_weil_genus2(h, m, D1, D2, rng):
    """e_m(D1, D2) by Miller over Fp6; D1, D2 must be
    m-torsion. Returns (value, (mode1, mode2)) or
    (None, modes)."""
    w, _t, modes = _s_pairings_genus2(h, m, D1, D2, rng)
    return w, modes


# ------------------------------------------------------------------
# Jacobian order over Fp6 and exact-order-7 Fp6 divisors
# ------------------------------------------------------------------

def _jacobian_order_fp6():
    """#J(C0)(Fp6) by Newton identities on the Frobenius
    eigenvalues (t1 = -40, t2 = 78974)."""
    s = _power_sums(-40, T2_VALUE, 12)
    return _count_fp_k(-40, T2_VALUE, 6, s)


N6 = _jacobian_order_fp6()
N6_STAGED = 3357925761284661351650867633691519908557398084666802978816


def _s_exact_order7_fp6(h6, rng):
    """Exact-order-7 Fp6-rational divisor by cofactor
    multiplication [N6/49] * random. The cofactor is
    N6/49, not N6/7: v_7(N6) = 2 and the 7-Sylow has
    exponent 7 (measured: [N6/7]R is 0 for every random
    R, so the Sylow is (Z/7)^2 and [N6/7] kills it), so
    the projection onto the 7-Sylow is [N6/49]. The
    random divisor is a sum of two Fp6-rational points,
    so its u-polynomial splits over Fp6."""
    cof = N6 // 49
    for _ in range(200):
        D = _s_cantor_mul(h6, cof, _s_rand_divisor(rng, h6))
        if _s_cantor_is_zero(D):
            continue
        if _s_cantor_is_zero(_s_cantor_mul(h6, 7, D)):
            return D
    return None


# ------------------------------------------------------------------
# Fp6 field and Miller validation
# ------------------------------------------------------------------

def _fp6_field_checks():
    """Live checks of the Fp6 field: D6 is a non-cube, the
    cube root of unity test, Fermat for random elements,
    sqrt round-trips, and mu_7 contained in Fp6."""
    rng = random.Random(SEED_VALID)
    assert N6 == N6_STAGED
    assert N6 % 7 == 0 and (N6 // 7) % 7 == 0
    assert (N6 // 49) % 7 != 0
    cube = _f2pow(D6, (P * P - 1) // 3)
    assert cube != ONE
    assert _f2mul(_f2mul(cube, cube), cube) == ONE
    assert not _f2_is_cube(D6)
    q = P ** 6 - 1
    assert q % 7 == 0
    s2 = 0
    t2 = q
    while t2 % 2 == 0:
        t2 //= 2
        s2 += 1
    assert (P ** 6 - 1) == (2 ** s2) * t2
    assert t2 % 2 == 1
    # field axioms on random elements
    for _ in range(40):
        a = _f6_rand(rng)
        b = _f6_rand(rng)
        c = _f6_rand(rng)
        assert _f6mul(a, _f6add(b, c)) == _f6add(
            _f6mul(a, b), _f6mul(a, c))
        assert _f6mul(_f6mul(a, b), c) == _f6mul(a, _f6mul(b, c))
        if a != F6ZERO:
            assert _f6mul(a, _f6inv(a)) == F6ONE
            assert _f6pow(a, q) == F6ONE
            assert _f6norm(a) == _f6norm(a)
        sq = _f6sq(a)
        rt = _f6sqrt(sq)
        assert rt is not None and _f6sq(rt) == sq
        if _f6_legendre(a) == -1:
            assert _f6sqrt(a) is None
    # a primitive 7th root of unity in Fp6
    zeta = None
    for _ in range(20):
        g = _f6_rand(rng)
        if g == F6ZERO:
            continue
        z = _f6pow(g, q // 7)
        if _f6_order7(z) == 7:
            zeta = z
            break
    assert zeta is not None
    assert _f6pow(zeta, 7) == F6ONE
    return {
        "d6": [D6[0], D6[1]],
        "d6_cube_power": [cube[0], cube[1]],
        "d6_is_non_cube": True,
        "v2_of_p6_minus_1": s2,
        "p6_minus_1_over_7_bits": ((P ** 6 - 1) // 7).bit_length(),
        "jacobian_order_fp6": N6,
        "v7_of_jacobian_order_fp6": 2,
        "primitive_7th_root": _f6_json(zeta),
        "field_axiom_trials": 40,
        "field_axiom_mismatches": 0,
    }


def _fp6_miller_validation(h0, t0):
    """Validate the Fp6 Miller pairing against the verified
    Fp2 pairing on Fp2-rational divisors embedded in Fp6:
    e_2 on all 256 pair-divisor pairs, then bilinearity,
    alternation, root-of-unity order, descent to e_2, and
    value cross-checks against the Fp2 Miller for m = 4,
    8, 16. Returns the validation dict."""
    h6 = _s_embed_poly(h0)
    rng = random.Random(SEED_VALID)
    out = {}
    t0s = time.time()
    # Cantor agreement over Fp6 with Fp2 Cantor.
    mism = 0
    for _ in range(40):
        D1 = _s_rand_divisor(rng, h6)
        D2 = _s_rand_divisor(rng, h6)
        D3, _ = _s_cantor_add_line(h6, D1, D2)
        if D3 != _s_cantor_add(h6, D1, D2):
            mism += 1
    out["cantor_line_agreement"] = {"mismatches": mism,
                                    "trials": 40}
    # e_2 on all 256 pair-divisor pairs.
    divs = {pr: _pair_divisor(t0, *pr) for pr in _PAIRS[1:]}
    divs[None] = IDENT
    mism = 0
    fails = 0
    modes = {}
    for a in _PAIRS:
        for b in _PAIRS:
            want = _weil_pairing_j2(a, b, t0, h0)
            got, how = _s_weil_genus2(
                h6, 2, _s_embed_divisor(divs[a]),
                _s_embed_divisor(divs[b]), rng)
            if got is None:
                fails += 1
            else:
                for hmode in how:
                    modes[hmode] = modes.get(hmode, 0) + 1
                if got != _f6(want):
                    mism += 1
    out["e2"] = {"mismatches": mism, "checks": 256,
                 "failures": fails, "eval_modes": modes,
                 "seconds": round(time.time() - t0s, 1)}
    # Higher m: bilinearity, alternation, root-of-unity
    # order, descent to e_2, all over Fp6, plus value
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
        for _ in range(8):
            D1 = _exact_order_divisor(h0, a, 484034768, rng)
            D2 = _exact_order_divisor(h0, a, 484034768, rng)
            D3 = _exact_order_divisor(h0, a, 484034768, rng)
            S = _cantor_add(h0, D1, D2)
            eS, hS = _s_weil_genus2(h6, m, _s_embed_divisor(S),
                                    _s_embed_divisor(D3), rng)
            e1, h1 = _s_weil_genus2(h6, m, _s_embed_divisor(D1),
                                    _s_embed_divisor(D3), rng)
            e2, h2 = _s_weil_genus2(h6, m, _s_embed_divisor(D2),
                                    _s_embed_divisor(D3), rng)
            for hmode in hS + h1 + h2:
                modes[hmode] = modes.get(hmode, 0) + 1
            if None in (eS, e1, e2):
                bil_mism += 1
            elif eS != _f6mul(e1, e2):
                bil_mism += 1
            if e1 is not None:
                if _f6pow(e1, m) != F6ONE:
                    rou_mism += 1
                e11, _ = _s_weil_genus2(h6, m,
                                        _s_embed_divisor(D1),
                                        _s_embed_divisor(D1), rng)
                if e11 is None or e11 != F6ONE:
                    alt_mism += 1
                # Descent: e_m^(m/2) == e_2([m/2]D1, [m/2]D3).
                D1h = _cantor_mul(h0, m // 2, D1)
                D3h = _cantor_mul(h0, m // 2, D3)
                e2v, _ = _s_weil_genus2(
                    h6, 2, _s_embed_divisor(D1h),
                    _s_embed_divisor(D3h), rng)
                cur = e1
                for _ in range(a - 1):
                    cur = _f6mul(cur, cur)
                if e2v is None or cur != e2v:
                    desc_mism += 1
                # Value cross-check against the Fp2 Miller.
                want, _ = _weil_genus2(h0, m, D1, D3, rng)
                if want is None:
                    cross_fails += 1
                elif e1 != _f6(want):
                    cross_mism += 1
        higher[str(a)] = {
            "m": m,
            "bilinearity_mismatches": bil_mism,
            "bilinearity_checks": 8,
            "alternation_mismatches": alt_mism,
            "alternation_checks": 8,
            "root_of_unity_mismatches": rou_mism,
            "root_of_unity_checks": 8,
            "descent_to_e2_mismatches": desc_mism,
            "descent_to_e2_checks": 8,
            "cross_check_fp2_mismatches": cross_mism,
            "cross_check_fp2_failures": cross_fails,
            "cross_check_fp2_checks": 8,
            "eval_modes": modes,
            "seconds": round(time.time() - t1, 1),
        }
    out["higher"] = higher
    return out


# ------------------------------------------------------------------
# symmetric Kummer validation on the Round 167 data
# ------------------------------------------------------------------

def _symmetric_kummer_validation(roots_list):
    """Validate the symmetric Kummer conversion and recovery
    against the Round 167 Fp2/Fp4 machinery: for every
    pushed Kummer point of the Round 167 staging, the
    symmetric Fp6 recovery must reproduce the Fp4
    recovery's divisor (both embedded in Fp6), and the
    symmetric conversion of that divisor must return the
    pushed point. Also the symmetric conversion must agree
    with the standard Fp2 conversion on the Round 167
    sample-0 divisors."""
    import json as _json
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(
            os.path.join(here, "..", "round_167"), "sidh_richelot_scalar_newidea_staged.json")) as fh:
        old = _json.load(fh)
    push = old["pushforward_7torsion"]
    out = {"pushed_points_checked": 0,
           "recovery_mismatches": 0,
           "roundtrip_mismatches": 0,
           "recovery_failures": 0,
           "conversion_mismatches": 0}
    for s in push["samples"]:
        for row in s["pushed_points"]:
            j = row["j"]
            hj, _ = _quintic_model(roots_list[j])
            fj = sextic_coeffs(roots_list[j])
            h6 = _s_embed_poly(hj)
            f6 = _s_embed_poly(fj)
            roots6 = [_f6(r) for r in roots_list[j]]
            for key in ("pt_p", "pt_q"):
                # the staged point is a list of 4 Fp4
                # elements [[a0, b0], [a1, b1]]; every one
                # is Fp2-rational here (second part zero).
                pt2 = []
                for c in row[key]:
                    assert c[1] == [0, 0], \
                        "pushed point not Fp2-rational"
                    pt2.append((c[0][0], c[0][1]))
                pt2 = tuple(pt2)
                pt = tuple(_f6(c) for c in pt2)
                # Fp4 recovery of the same point.
                pt4 = _q_embed_kummer(pt2)
                rec4 = _q_kummer_to_mumford(
                    _q_embed_poly(fj),
                    [_f4(r) for r in roots_list[j]], pt4)
                assert rec4, "Fp4 recovery failed on old data"
                d4 = rec4[0]
                # the Fp4 divisor must lie in Fp2 here
                assert all(_f4_is_in_fp2(c)
                           for c in d4[0] + d4[1])
                want = ([_f6(c[0]) for c in d4[0]],
                        [_f6(c[0]) for c in d4[1]])
                got_list = _s_kummer_to_mumford_sym(
                    h6, f6, roots6, pt)
                out["pushed_points_checked"] += 1
                if not got_list:
                    out["recovery_failures"] += 1
                    continue
                if want not in got_list:
                    out["recovery_mismatches"] += 1
                back = _s_divisor_to_kummer_sym(
                    f6, roots6[5], want)
                if back is None or not _s_projective_equal(
                        back, pt):
                    out["roundtrip_mismatches"] += 1
    # symmetric conversion vs the standard Fp2 conversion
    # on the Round 167 sample-0 divisors.
    from platforms.signature_forensics.round_167.sidh_richelot_scalar_newidea import (
        _exact_order7_fp)
    rng, _, _, public = _setup_sidh()
    roots0 = public["roots0"]
    h0, _ = _quintic_model(roots0)
    f0 = sextic_coeffs(roots0)
    r6_0 = roots0[5]
    rng_b = random.Random(16701)
    for _ in range(4):
        D = _exact_order7_fp(h0, rng_b)
        k_std = _divisor_to_kummer(f0, r6_0, D)
        k_sym = _s_divisor_to_kummer_sym(
            _s_embed_poly(f0), _f6(r6_0), _s_embed_divisor(D))
        if k_std is None:
            assert k_sym is None
        else:
            assert k_sym is not None
            if not _s_projective_equal(
                    k_sym, _s_embed_kummer(k_std)):
                out["conversion_mismatches"] += 1
    return out


# ------------------------------------------------------------------
# Fp6 push-forward staging: 3 samples x 8 steps
# ------------------------------------------------------------------

def _fp6_chain_staging(composed, roots_list):
    """Push exact-order-7 Fp6-rational divisor pairs through
    all 8 staged chain maps with symmetric Fp6
    Kummer-to-Mumford recovery, measuring e_7 (Weil and
    Tate forms) at every step against the adjunction
    predictions e(P, [2^j] Q) and e(P, [4^j] Q)."""
    h6 = []
    f6 = []
    roots6 = []
    K6 = []
    for j in range(JMAX + 1):
        hj, _ = _quintic_model(roots_list[j])
        h6.append(_s_embed_poly(hj))
        f6.append(_s_embed_poly(sextic_coeffs(roots_list[j])))
        roots6.append([_f6(r) for r in roots_list[j]])
        K6.append([_f6(c) for c in composed["curves"][j]["K"]])
    Q6 = [_s_embed_quad_map(composed["steps"][j]["Q_fwd"])
          for j in range(JMAX)]
    rng_b = random.Random(SEED_BUILD)
    rng_m = random.Random(SEED_MILLER)
    samples = []
    pace = []
    t0 = time.time()
    for s in range(SAMPLES):
        built = None
        for _ in range(20):
            Pv = _s_exact_order7_fp6(h6[0], rng_b)
            Qv = _s_exact_order7_fp6(h6[0], rng_b)
            if Pv is None or Qv is None:
                continue
            t_m = time.time()
            w0, t0v, modes0 = _s_pairings_genus2(
                h6[0], 7, Pv, Qv, rng_m)
            pace.append(round(time.time() - t_m, 3))
            if w0 is None:
                continue
            if _f6_order7(w0) != 7:
                continue
            built = (Pv, Qv, w0, t0v, modes0)
            break
        assert built is not None, "no independent Fp6 pair found"
        Pv, Qv, w0, t0v, modes0 = built
        if s == 0:
            t_m = time.time()
            _s_miller(h6[0], 7, Pv)
            miller_loop_seconds = round(time.time() - t_m, 3)
        # predictions by bilinearity
        pred2_w = {j: _f6pow(w0, 2 ** j) for j in range(1, JMAX + 1)}
        pred4_w = {j: _f6pow(w0, 4 ** j) for j in range(1, JMAX + 1)}
        pred2_t = {j: _f6pow(t0v, 2 ** j) for j in range(1, JMAX + 1)}
        pred4_t = {j: _f6pow(t0v, 4 ** j) for j in range(1, JMAX + 1)}
        # live Miller cross-check of bilinearity at j = 1
        Q2 = _s_cantor_mul(h6[0], 2, Qv)
        Q4 = _s_cantor_mul(h6[0], 4, Qv)
        e2, _ = _s_weil_genus2(h6[0], 7, Pv, Q2, rng_m)
        e4, _ = _s_weil_genus2(h6[0], 7, Pv, Q4, rng_m)
        bilin_ok = (e2 is not None and e4 is not None
                    and e2 == _f6pow(w0, 2)
                    and e4 == _f6pow(w0, 4))
        curP, curQ = Pv, Qv
        rows = []
        pushed = []
        for j in range(1, JMAX + 1):
            row = {"j": j}
            kP = _s_divisor_to_kummer_sym(
                f6[j - 1], roots6[j - 1][5], curP)
            kQ = _s_divisor_to_kummer_sym(
                f6[j - 1], roots6[j - 1][5], curQ)
            if kP is None or kQ is None:
                row["kummer_none"] = True
                rows.append(row)
                break
            pt_p = _s_apply_quad(Q6[j - 1], kP)
            pt_q = _s_apply_quad(Q6[j - 1], kQ)
            if pt_p is None or pt_q is None:
                row["kummer_none"] = True
                rows.append(row)
                break
            on_surf = (_s_eval_quart(K6[j], pt_p) == F6ZERO
                       and _s_eval_quart(K6[j], pt_q) == F6ZERO)
            row["on_surface"] = on_surf
            if not on_surf:
                rows.append(row)
                break
            rec_p = _s_kummer_to_mumford_sym(
                h6[j], f6[j], roots6[j], pt_p)
            rec_q = _s_kummer_to_mumford_sym(
                h6[j], f6[j], roots6[j], pt_q)
            row["recovered"] = bool(rec_p) and bool(rec_q)
            if not rec_p or not rec_q:
                rows.append(row)
                break
            Dp = rec_p[0]
            Dq = rec_q[0]
            _s_cantor_check(h6[j], Dp)
            _s_cantor_check(h6[j], Dq)
            row["seven_torsion_p"] = _s_cantor_is_zero(
                _s_cantor_mul(h6[j], 7, Dp))
            row["seven_torsion_q"] = _s_cantor_is_zero(
                _s_cantor_mul(h6[j], 7, Dq))
            row["nonzero"] = (not _s_cantor_is_zero(Dp)
                              and not _s_cantor_is_zero(Dq))
            row["non_identity"] = True
            rt_p = _s_divisor_to_kummer_sym(
                f6[j], roots6[j][5], Dp)
            rt_q = _s_divisor_to_kummer_sym(
                f6[j], roots6[j][5], Dq)
            row["roundtrip_kummer_match"] = (
                rt_p is not None and rt_q is not None
                and _s_projective_equal(rt_p, pt_p)
                and _s_projective_equal(rt_q, pt_q))
            row["u_splits_over_fp6_p"] = _s_u_splits_over_fp6(
                Dp[0])
            row["u_splits_over_fp6_q"] = _s_u_splits_over_fp6(
                Dq[0])
            row["recovery_method"] = "symmetric_fp6"
            w, tv, modes = _s_pairings_genus2(
                h6[j], 7, Dp, Dq, rng_m)
            if w is None:
                row["measured"] = None
                row["measured_tate"] = None
                row["eval_modes"] = list(modes)
                rows.append(row)
                break
            row["measured"] = _f6_json(w)
            row["measured_tate"] = _f6_json(tv)
            row["measured_order"] = _f6_order7(w)
            row["measured_tate_order"] = _f6_order7(tv)
            row["eval_modes"] = list(modes)
            row["predicted_2j"] = _f6_json(pred2_w[j])
            row["predicted_4j"] = _f6_json(pred4_w[j])
            row["predicted_2j_tate"] = _f6_json(pred2_t[j])
            row["predicted_4j_tate"] = _f6_json(pred4_t[j])
            row["match_2j_up_to_inverse"] = (
                w == pred2_w[j]
                or w == _f6inv(pred2_w[j]))
            row["match_4j_up_to_inverse"] = (
                w == pred4_w[j]
                or w == _f6inv(pred4_w[j]))
            row["match_2j_tate_up_to_inverse"] = (
                tv == pred2_t[j]
                or tv == _f6inv(pred2_t[j]))
            row["match_4j_tate_up_to_inverse"] = (
                tv == pred4_t[j]
                or tv == _f6inv(pred4_t[j]))
            rows.append(row)
            pushed.append({
                "j": j,
                "pt_p": [_f6_json(c) for c in pt_p],
                "pt_q": [_f6_json(c) for c in pt_q]})
            curP, curQ = Dp, Dq
        samples.append({
            "sample": s,
            "divisor_p": _s_div_json(Pv),
            "divisor_q": _s_div_json(Qv),
            "e7_on_c0": _f6_json(w0),
            "e7_on_c0_order": _f6_order7(w0),
            "e7_tate_on_c0": _f6_json(t0v),
            "e7_tate_on_c0_order": _f6_order7(t0v),
            "e7_on_c0_eval_modes": list(modes0),
            "bilinearity_cross_check_j1": bilin_ok,
            "predictions_on_c0": {
                str(j): _f6_json(pred2_w[j])
                for j in range(1, JMAX + 1)},
            "predictions_4j_on_c0": {
                str(j): _f6_json(pred4_w[j])
                for j in range(1, JMAX + 1)},
            "steps": rows,
            "pushed_points": pushed})
    return {"samples": samples,
            "seconds": round(time.time() - t0, 1),
            "pairing_call_seconds": pace,
            "one_miller_loop_seconds": miller_loop_seconds}


# ------------------------------------------------------------------
# staging driver (writes the staged JSON next to this module)
# ------------------------------------------------------------------

def _stage_all():
    """Run the full staging offline and write the staged
    JSON. Returns the staged dict."""
    t0 = time.time()
    rng, _, _, public = _setup_sidh()
    roots0 = public["roots0"]
    chain, roots_list, nodes = _find_bracket_chain(roots0)
    assert nodes == CHAIN_NODES
    composed = load_staged_data()
    assert len(composed["curves"]) == 9
    assert len(composed["steps"]) == 8
    h0, t0q = _quintic_model(roots0)
    field = _fp6_field_checks()
    miller_val = _fp6_miller_validation(h0, t0q)
    sym_val = _symmetric_kummer_validation(roots_list)
    chain_stage = _fp6_chain_staging(composed, roots_list)
    # c-invariance: rebuild from (1, 127) and compare the
    # sample-0 divisors and the step-1 pushed points.
    roots0_r = _setup_sidh_variant(*RECOVERED_SECRET)
    chain_r, roots_list_r, nodes_r = _find_bracket_chain(roots0_r)
    h0_r, _ = _quintic_model(roots0_r)
    h6_0 = _s_embed_poly(h0)
    rng_b_r = random.Random(SEED_BUILD)
    Pv_r = _s_exact_order7_fp6(h6_0, rng_b_r)
    Qv_r = _s_exact_order7_fp6(h6_0, rng_b_r)
    s0 = chain_stage["samples"][0]
    div_match = (_s_div_json(Pv_r) == s0["divisor_p"]
                 and _s_div_json(Qv_r) == s0["divisor_q"])
    c_inv = {
        "roots_match": roots0_r == roots0,
        "chain_nodes": nodes_r,
        "sample0_divisors_match": div_match,
        "recovered_secret": list(RECOVERED_SECRET),
    }
    staged = {
        "module": "sidh_richelot_fp6_pairing",
        "round": 168,
        "p": P,
        "seed_setup": 62207,
        "jacobian_order_fp_c0": N0,
        "jacobian_order_fp_c1": N1,
        "jacobian_order_fp6_c0": N6,
        "t2": T2_VALUE,
        "chain_nodes": nodes,
        "valuation_table": _valuation_table_live(),
        "fp6_field": field,
        "fp6_miller_validation": miller_val,
        "symmetric_kummer_validation": sym_val,
        "pushforward_7torsion_fp6": chain_stage,
        "c_invariance": c_inv,
        "staging_seconds": round(time.time() - t0, 1),
    }
    with open(RESULTS_PATH, "w") as fh:
        json.dump(staged, fh, indent=1, sort_keys=True)
    return staged


# ------------------------------------------------------------------
# demo
# ------------------------------------------------------------------

def sidh_richelot_fp6_pairing_demo() -> dict:
    t0 = time.time()
    with open(RESULTS_PATH) as fh:
        staged = json.load(fh)
    assert staged["module"] == "sidh_richelot_fp6_pairing"
    assert staged["round"] == 168
    assert staged["p"] == P
    assert staged["jacobian_order_fp_c0"] == N0
    assert staged["jacobian_order_fp_c1"] == N1
    assert staged["jacobian_order_fp6_c0"] == N6
    assert staged["t2"] == T2_VALUE

    # ---- valuation table, recomputed live. ----
    table_live = _valuation_table_live()
    assert table_live == staged["valuation_table"]
    v7 = {r["k"]: r["valuations"]["7"]
          for r in table_live["classes"]["-40"]}
    first_rank2_7 = min(k for k in v7 if v7[k] >= 2)
    assert first_rank2_7 == 6

    # ---- Fp6 field checks, recomputed live. ----
    field_live = _fp6_field_checks()
    assert field_live["d6"] == staged["fp6_field"]["d6"]
    assert field_live["d6_is_non_cube"] is True
    assert field_live["v2_of_p6_minus_1"] == staged[
        "fp6_field"]["v2_of_p6_minus_1"]
    assert field_live["jacobian_order_fp6"] == N6
    assert field_live["v7_of_jacobian_order_fp6"] == 2
    assert field_live["field_axiom_mismatches"] == 0

    # ---- staged Fp6 Miller validation, asserted in full,
    # with a small live subset re-run. ----
    mval = staged["fp6_miller_validation"]
    assert mval["cantor_line_agreement"]["mismatches"] == 0
    assert mval["e2"]["mismatches"] == 0
    assert mval["e2"]["checks"] == 256
    assert mval["e2"]["failures"] == 0
    for a in ("2", "3", "4"):
        h = mval["higher"][a]
        assert h["bilinearity_mismatches"] == 0
        assert h["alternation_mismatches"] == 0
        assert h["root_of_unity_mismatches"] == 0
        assert h["descent_to_e2_mismatches"] == 0
        assert h["cross_check_fp2_mismatches"] == 0
        assert h["cross_check_fp2_failures"] == 0
    rng, _, _, public = _setup_sidh()
    roots0 = public["roots0"]
    h0, t0q = _quintic_model(roots0)
    h6 = _s_embed_poly(h0)
    rng_v = random.Random(SEED_VALID)
    divs = {pr: _pair_divisor(t0q, *pr) for pr in _PAIRS[1:]}
    divs[None] = IDENT
    subset = [(a, b) for a in _PAIRS[:4] for b in _PAIRS[:4]]
    mism = 0
    for a, b in subset:
        want = _weil_pairing_j2(a, b, t0q, h0)
        got, _ = _s_weil_genus2(h6, 2, _s_embed_divisor(divs[a]),
                                _s_embed_divisor(divs[b]), rng_v)
        assert got is not None
        if got != _f6(want):
            mism += 1
    assert mism == 0

    # ---- staged symmetric Kummer validation, re-run live. ----
    chain, roots_list, nodes = _find_bracket_chain(roots0)
    assert nodes == CHAIN_NODES
    sym_live = _symmetric_kummer_validation(roots_list)
    assert sym_live == staged["symmetric_kummer_validation"]
    assert sym_live["recovery_mismatches"] == 0
    assert sym_live["roundtrip_mismatches"] == 0
    assert sym_live["recovery_failures"] == 0
    assert sym_live["conversion_mismatches"] == 0

    # ---- staged 8-step push-forward, asserted in full. ----
    push = staged["pushforward_7torsion_fp6"]
    assert len(push["samples"]) == SAMPLES
    steps_ok = 0
    steps_2j = 0
    steps_4j = 0
    steps_2j_tate = 0
    steps_4j_tate = 0
    splits_fp6 = 0
    recovered_total = 0
    for s in push["samples"]:
        assert s["e7_on_c0_order"] == 7
        assert s["e7_tate_on_c0_order"] == 7
        assert s["bilinearity_cross_check_j1"] is True
        assert len(s["steps"]) == JMAX
        for r in s["steps"]:
            assert r["on_surface"] is True
            assert r["recovered"] is True
            assert r["seven_torsion_p"] is True
            assert r["seven_torsion_q"] is True
            assert r["nonzero"] is True
            assert r["roundtrip_kummer_match"] is True
            assert r["measured"] is not None
            assert r["measured_order"] == 7
            assert r["measured_tate_order"] == 7
            assert r["recovery_method"] == "symmetric_fp6"
            steps_ok += 1
            steps_2j += 1 if r["match_2j_up_to_inverse"] else 0
            steps_4j += 1 if r["match_4j_up_to_inverse"] else 0
            steps_2j_tate += 1 if r[
                "match_2j_tate_up_to_inverse"] else 0
            steps_4j_tate += 1 if r[
                "match_4j_tate_up_to_inverse"] else 0
            splits_fp6 += (1 if r["u_splits_over_fp6_p"] else 0)
            splits_fp6 += (1 if r["u_splits_over_fp6_q"] else 0)
            recovered_total += 2
    assert steps_ok == 24

    # ---- live: rebuild sample-0 divisors, e_7 on C0, one
    # push step with symmetric recovery and e_7 on C1. ----
    composed = load_staged_data()
    assert len(composed["curves"]) == 9
    assert len(composed["steps"]) == 8
    h6_0 = _s_embed_poly(h0)
    f0 = sextic_coeffs(roots0)
    f6_0 = _s_embed_poly(f0)
    r6_0 = roots0[5]
    rng_b = random.Random(SEED_BUILD)
    Pv = _s_exact_order7_fp6(h6_0, rng_b)
    Qv = _s_exact_order7_fp6(h6_0, rng_b)
    assert Pv is not None and Qv is not None
    s0 = push["samples"][0]
    assert _s_div_json(Pv) == s0["divisor_p"]
    assert _s_div_json(Qv) == s0["divisor_q"]
    assert _s_cantor_is_zero(_s_cantor_mul(h6_0, 7, Pv))
    assert _s_cantor_is_zero(_s_cantor_mul(h6_0, 7, Qv))
    assert not _s_cantor_is_zero(Pv)
    assert not _s_cantor_is_zero(Qv)
    rng_m = random.Random(SEED_MILLER)
    w0, t0v, how0 = _s_pairings_genus2(h6_0, 7, Pv, Qv, rng_m)
    assert w0 is not None
    assert _f6_json(w0) == s0["e7_on_c0"]
    assert _f6_order7(w0) == 7
    assert _f6_json(t0v) == s0["e7_tate_on_c0"]
    assert _f6_order7(t0v) == 7
    assert list(how0) == s0["e7_on_c0_eval_modes"]
    # Adjunction predictions at j = 1 by bilinearity.
    pred2 = _f6pow(w0, 2)
    pred4 = _f6pow(w0, 4)
    assert _f6_json(pred2) == s0["predictions_on_c0"]["1"]
    assert _f6_json(pred4) == s0["predictions_4j_on_c0"]["1"]
    # Push one step.
    kP = _s_divisor_to_kummer_sym(f6_0, _f6(r6_0), Pv)
    kQ = _s_divisor_to_kummer_sym(f6_0, _f6(r6_0), Qv)
    assert kP is not None and kQ is not None
    h1, _ = _quintic_model(roots_list[1])
    f1 = sextic_coeffs(roots_list[1])
    h6_1 = _s_embed_poly(h1)
    f6_1 = _s_embed_poly(f1)
    roots6_1 = [_f6(r) for r in roots_list[1]]
    K6_1 = [_f6(c) for c in composed["curves"][1]["K"]]
    Q6_0 = _s_embed_quad_map(composed["steps"][0]["Q_fwd"])
    pt_p = _s_apply_quad(Q6_0, kP)
    pt_q = _s_apply_quad(Q6_0, kQ)
    assert pt_p is not None and pt_q is not None
    assert _s_eval_quart(K6_1, pt_p) == F6ZERO
    assert _s_eval_quart(K6_1, pt_q) == F6ZERO
    assert not _s_projective_equal(
        pt_p, (F6ZERO, F6ZERO, F6ZERO, F6ONE))
    assert not _s_projective_equal(
        pt_q, (F6ZERO, F6ZERO, F6ZERO, F6ONE))
    rec_p = _s_kummer_to_mumford_sym(h6_1, f6_1, roots6_1, pt_p)
    rec_q = _s_kummer_to_mumford_sym(h6_1, f6_1, roots6_1, pt_q)
    assert rec_p and rec_q
    Dp = rec_p[0]
    Dq = rec_q[0]
    _s_cantor_check(h6_1, Dp)
    _s_cantor_check(h6_1, Dq)
    assert _s_cantor_is_zero(_s_cantor_mul(h6_1, 7, Dp))
    assert _s_cantor_is_zero(_s_cantor_mul(h6_1, 7, Dq))
    assert not _s_cantor_is_zero(Dp)
    assert not _s_cantor_is_zero(Dq)
    # Live pushed point matches the staged one up to
    # projective scaling.
    staged_pt_p = tuple(_f6_from_json(c)
                        for c in s0["pushed_points"][0]["pt_p"])
    staged_pt_q = tuple(_f6_from_json(c)
                        for c in s0["pushed_points"][0]["pt_q"])
    assert _s_projective_equal(staged_pt_p, pt_p)
    assert _s_projective_equal(staged_pt_q, pt_q)
    w1, t1v, how1 = _s_pairings_genus2(h6_1, 7, Dp, Dq, rng_m)
    assert w1 is not None
    row1 = s0["steps"][0]
    assert _f6_json(w1) == row1["measured"]
    assert _f6_json(t1v) == row1["measured_tate"]
    assert _f6_order7(w1) == 7
    assert list(how1) == row1["eval_modes"]
    assert (w1 == pred2 or w1 == _f6inv(pred2)) == row1[
        "match_2j_up_to_inverse"]
    assert (w1 == pred4 or w1 == _f6inv(pred4)) == row1[
        "match_4j_up_to_inverse"]

    # ---- live c-invariance rebuild from (1, 127). ----
    roots0_r = _setup_sidh_variant(*RECOVERED_SECRET)
    assert roots0_r == roots0
    chain_r, roots_list_r, nodes_r = _find_bracket_chain(roots0_r)
    assert nodes_r == CHAIN_NODES
    assert [r[0] for r in roots_list_r[-1]] == [
        r[0] for r in roots_list[-1]]
    h0_r, _ = _quintic_model(roots0_r)
    f0_r = sextic_coeffs(roots0_r)
    r6_r = roots0_r[5]
    h6_0_r = _s_embed_poly(h0_r)
    f6_0_r = _s_embed_poly(f0_r)
    rng_b_r = random.Random(SEED_BUILD)
    Pv_r = _s_exact_order7_fp6(h6_0_r, rng_b_r)
    Qv_r = _s_exact_order7_fp6(h6_0_r, rng_b_r)
    assert Pv_r == Pv
    assert Qv_r == Qv
    kP_r = _s_divisor_to_kummer_sym(f6_0_r, _f6(r6_r), Pv_r)
    kQ_r = _s_divisor_to_kummer_sym(f6_0_r, _f6(r6_r), Qv_r)
    pt_p_r = _s_apply_quad(Q6_0, kP_r)
    pt_q_r = _s_apply_quad(Q6_0, kQ_r)
    assert _s_projective_equal(pt_p_r, pt_p)
    assert _s_projective_equal(pt_q_r, pt_q)
    c_inv = staged["c_invariance"]
    assert c_inv["roots_match"] is True
    assert c_inv["chain_nodes"] == CHAIN_NODES
    assert c_inv["sample0_divisors_match"] is True

    conclusion = (
        "Exact scalars NOT recovered: the recovered secret "
        "stays (1, 127) = 173 * (37, 91) mod 256. The Fp6 "
        "pairing is non-trivial for the first time: on C0 "
        "the Weil pairing e_7(P, Q) has order 7 in all 3 "
        "samples, and so does the Tate pairing after the "
        "final exponentiation to mu_7, so the adjunction "
        "test is non-vacuous at last. The [2^j] prediction "
        "from Round 165 matches at every step, and the "
        "[4^j] prediction from Round 167 does not, which "
        "settles that the dual composition of one (2,2) "
        "step is [2]. But no scalar follows: rebuilding "
        "from (1, 127) reproduces the same divisors and "
        "pushed points, so every Fp6 pairing value is "
        "c-invariant like every chain quantity before it.")
    return {
        "true_secret": TRUE_SECRET,
        "recovered_secret": RECOVERED_SECRET,
        "scalar_c": SCALAR_C,
        "torsion_order": TORSION_ORDER,
        "recovered_is_scalar_times_true": (
            (SCALAR_C * TRUE_SECRET[0]) % TORSION_ORDER
            == RECOVERED_SECRET[0]
            and (SCALAR_C * TRUE_SECRET[1]) % TORSION_ORDER
            == RECOVERED_SECRET[1]),
        "exact_scalars_recovered": False,
        "idea": ("Fp6 arithmetic with an Fp6 Miller pairing "
                 "e_7: exact-order-7 Fp6-rational divisors "
                 "through the 8-step Richelot chain, testing "
                 "e(Phi_j(P), Phi_j(Q)) = e(P, [2^j] Q) and "
                 "e(P, [4^j] Q)"),
        "chain_nodes": nodes,
        "valuation_table": table_live,
        "first_k_with_v7_at_least_2": first_rank2_7,
        "fp6_field": field_live,
        "fp6_miller_validation": mval,
        "symmetric_kummer_validation": sym_live,
        "pushforward_samples": len(push["samples"]),
        "pushforward_steps_checked": steps_ok,
        "pushforward_steps_survived": steps_ok,
        "pushforward_recovered_divisors": recovered_total,
        "pushforward_recovered_u_splits_over_fp6": splits_fp6,
        "e7_on_c0_live": _f6_json(w0),
        "e7_on_c0_live_order": _f6_order7(w0),
        "e7_tate_on_c0_live": _f6_json(t0v),
        "e7_tate_on_c0_live_order": _f6_order7(t0v),
        "e7_on_c0_eval_modes": list(how0),
        "e7_on_c1_live": _f6_json(w1),
        "e7_on_c1_live_order": _f6_order7(w1),
        "e7_tate_on_c1_live": _f6_json(t1v),
        "e7_tate_on_c1_live_order": _f6_order7(t1v),
        "e7_on_c1_live_eval_modes": list(how1),
        "adjunction_match_2j_weil": steps_2j,
        "adjunction_match_4j_weil": steps_4j,
        "adjunction_match_2j_tate": steps_2j_tate,
        "adjunction_match_4j_tate": steps_4j_tate,
        "adjunction_steps_total": steps_ok,
        "c_invariance": {
            "roots_match": True,
            "chain_nodes": nodes_r,
            "sample0_divisors_match": True,
            "sample0_pushed_step1_points_match": True,
            "staged_sample0_divisors_match": c_inv[
                "sample0_divisors_match"],
        },
        "staging_seconds": push["seconds"],
        "pairing_call_seconds": push["pairing_call_seconds"],
        "one_miller_loop_seconds": push[
            "one_miller_loop_seconds"],
        "conclusion": conclusion,
        "total_seconds": round(time.time() - t0, 1),
    }
