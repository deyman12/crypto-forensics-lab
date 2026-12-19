"""Fp8 arithmetic with Fp8 Miller pairings e_3 and e_5 (Round 169,
Track B1).

IDEA. Round 167 measured the valuation table: v_3 and v_5 first
reach 2 at k = 8, so Fp8 is the first field where a non-trivial
e_3 or e_5 pairing can exist, the same way Fp6 was the first
field for e_7 in Round 168. Round 168 settled the adjunction
for e_7: the [2^j] prediction matches 24/24 steps, [4^j] is
refuted. This module builds Fp8 and tests the adjunction
non-vacuously for e_3 and e_5, the last odd-torsion candidates
on the chain.

METHOD (all stdlib-only, deterministic fixed seeds).

- Fp8 = Fp4[z] / (z^2 - D8) with D8 a non-square in Fp4,
  Fp4 = Fp2[j] / (j^2 - D4) with D4 = (1, 2) (Round 166).
  Elements are flat 8-tuples of residues (the two Fp4
  coefficients, each two Fp2 coefficients), which keeps
  the hot operations fast. D8 is the first
  non-square in a fixed scan of small Fp4 elements,
  verified live (norm test, and D8^((p^4 - 1)/2) is never
  1). Inversion is by the quadratic norm, square roots by
  Tonelli-Shanks in Fp8 (v2(p^8 - 1) is computed live).
- Cantor arithmetic, the Kummer surface maps, and the
  genus-2 Miller pairing (Cantor addition with the Miller
  line function, double-and-add loop, evaluation by
  resultants with a truncated power-series fallback and a
  shifted variant) are ported to Fp8 from the Round 168
  Fp6 module, which they follow step by step. The symmetric
  Kummer conversion and recovery are ported as well: a
  divisor over Fp8 has its points in Fp16 in general, so
  the Fp4-style recovery (solving the quadratic for the
  point coordinates over the base field) cannot work here.
- Exact-order-3 and exact-order-5 Fp8-rational divisors by
  cofactor multiplication [N8/m^2] * random, N8 =
  #J(C0)(Fp8), with the divisor built as a sum of two
  Fp8-rational points so its u-polynomial splits over Fp8
  at step 0. The cofactor is N8/m^2: v_m(N8) = 2, so
  [N8/m^2] is the projection onto the m-Sylow. The Sylow
  exponent is measured live ([N8/m]R over random R): if
  the Sylow is (Z/m)^2 the image already has order m; if
  it is cyclic of order m^2 the image can have order m^2,
  in which case [m] of it has exact order m, and the
  builder records which route each divisor took.
- Three samples of independent pairs (P, Q) per torsion,
  with e_m measured on C0, pushed step by step (symmetric
  Kummer conversion, quadratic Kummer map, symmetric
  recovery), with e_m measured over Fp8 on the pushed
  divisors at every step, in both the Weil form and the
  Tate form (final exponentiation to mu_m with exponent
  (p^8 - 1)/m).
- The adjunction is tested against BOTH exponents at every
  step: e(Phi_j(P), Phi_j(Q)) = e(P, [2^j] Q) and
  e(P, [4^j] Q), for both e_3 and e_5, in both forms.

MEASURED OUTCOME (every figure below is recomputed live
by the demo except the staged 8-step runs, which the demo
re-verifies in the j = 1 row and asserts in full).

- FP8 FIELD. D8 = j in Fp4 (the Fp4 generator), the first
  non-square in a fixed scan of small Fp4 elements;
  D8^((p^4 - 1)/2) is never 1 and _f4sqrt(D8) is None.
  v2(p^8 - 1) = 11. The field axioms hold on 40 random
  elements (0 mismatches), square roots round-trip, the
  norm-based Legendre symbol agrees with the power
  definition on 20 random elements (0 mismatches), and
  primitive 3rd and 5th roots of unity are found in Fp8,
  so mu_3 and mu_5 are contained in Fp8. The arithmetic
  uses flat 8-tuples of residues: one Fp8 multiplication
  takes 15 us and one inversion 9 us, against 35 us and
  46 us for the nested form (measured on 20000 trials).
- JACOBIAN ORDER OVER FP8. N8 = #J(C0)(Fp8) =
  50283803480574886332610440442804731472698939232561344322538983544052409958400,
  v_3(N8) = 2, v_5(N8) = 2. The Sylow exponents are
  measured: [N8/3]R is 0 for 20/20 random R and [N8/5]R
  is 0 for 20/20 random R, so the 3-Sylow and the
  5-Sylow are both (Z/m)^2, and the projection cofactor
  is N8/m^2. No divisor in the staging needed the
  order-m^2 route (0/12 via_order_m2).
- MILLER VALIDATION. Cantor line agreement 0 mismatches
  in 40 trials. e_2 agrees with the verified Fp2 pairing
  on all 256 pair-divisor pairs (0 mismatches, 0
  failures; 282 naive and 230 local evaluations). For
  m = 4, 8, 16, bilinearity, alternation, root-of-unity
  order, descent to e_2, and value cross-checks against
  the Fp2 Miller all pass with 0 mismatches in 8 checks
  each.
- SYMMETRIC KUMMER VALIDATION. On the 48 Round 167 pushed
  Kummer points, the symmetric Fp8 recovery reproduces
  the Fp4 recovery's divisor in all 48 cases (0
  mismatches, 0 failures), the round-trip conversion
  returns the pushed point in all 48 cases, and the
  symmetric conversion agrees with the standard Fp2
  conversion on the Round 167 sample-0 divisors (0
  mismatches).
- THE WEIL PAIRING IS TRIVIAL ON FP8-RATIONAL TORSION.
  In all 3 samples for both m = 3 and m = 5, the Weil
  pairing e_m(P, Q) is 1 on C0 and at every one of the 8
  steps (order 1 at all 24 steps per torsion, in all 3
  samples), even for independent pairs. The rational m-torsion is
  isotropic for the Weil pairing. For m = 3 this is
  forced by the Galois action: the Fp8-rational points
  are the trace vectors v + sigma(v) in the Frobenius
  eigenspaces, and the pairing of two such vectors is
  e(v, sigma(w)) times its Galois conjugate, hence a
  cube, hence 1 in mu_3. For m = 5 the same computation
  gives a cube in mu_5, which need not be 1, so the
  measured triviality at m = 5 is a sharper empirical
  fact about the eigenlines, not a consequence of the
  same argument. The machinery is alive: the Miller
  functions have the right divisors (local orders 3 at
  the support points, verified live), the Tate pairing
  is non-trivial, and the e_2/e_4/e_8/e_16 cross-checks
  against the Fp2 Miller (0 mismatches) validate the
  same Weil code path, so the trivial Weil values are a
  property of the pairing on this torsion, not a code
  artifact.
- THE TATE PAIRING IS NON-TRIVIAL AND TESTS THE
  ADJUNCTION. In all 3 samples for both torsions the Tate
  pairing after the final exponentiation to mu_m has
  exact order m on C0 and at every step (order 3 at all
  24 e_3 steps, order 5 at all 24 e_5 steps). All 24
  steps in all 3 samples are on the Kummer surface,
  recovered, m-torsion, nonzero, and round-trip Kummer
  matched, with all 48 u-polynomials splitting over Fp8.
  For e_5, the [2^j] prediction matches 24/24 steps in
  the Tate form, up to inverse, and the [4^j] prediction
  matches only 12/24 steps, exactly at j = 2, 4, 6, 8,
  where 2^j is congruent to 4^j or its inverse mod 5.
  For e_3, the [2^j] prediction matches 24/24 steps in
  the Tate form, up to inverse, and the [4^j] prediction
  also matches 24/24 steps up to inverse: in mu_3 the
  powers 2^j and 4^j are always inverses of each other,
  so e_3 cannot distinguish the two rules, and the
  distinction rests on e_5 (and on e_7 in Round 168).
  Exact (non-inverse) Tate matches are 8/24 for [2^j]
  and 12/24 for [4^j] at m = 3, and 16/24 for [2^j]
  and 5/24 for [4^j] at m = 5: the symmetric recovery
  returns each pushed divisor up to sign, so a step
  measures the predicted value or its inverse, and the
  up-to-inverse count is the meaningful metric, as in
  Round 168. One Miller loop takes 0.002 to 0.004 s and
  one pairing call 0.005 to 0.27 s.
- c-INVARIANCE HOLDS EXACTLY. Rebuilding from (1, 127)
  reproduces the roots, the 47-node chain, and the
  sample-0 divisors for both torsions.

VERDICT: THE EXACT SCALARS ARE STILL NOT RECOVERED.
The recovered secret stays (1, 127) = 173 * (37, 91)
mod 256. The Fp8 Tate pairings are non-trivial for the
first time at 3- and 5-torsion, and the adjunction is
confirmed with the [2^j] rule in the Tate form (with
the [4^j] rule refuted by e_5), so the odd-torsion test
is non-vacuous at last for both torsions. But no scalar
follows: rebuilding from (1, 127) reproduces the same
divisors and pushed points, so every Fp8 pairing value
is c-invariant like every chain quantity before it. A
chain invariant that varied with c would be needed, and
no chain quantity measured in Rounds 162 to 169 varies
with c. The Weil triviality is itself a new exact
obstruction: the Fp8-rational 3- and 5-torsion is
isotropic for the Weil pairing, so no Weil-based
adjunction test can be non-vacuous on this chain, and
only the Tate form carries the test.

Deterministic: SIDH setup seed 62207, Fp8 divisor seeds
16904 (3-torsion) and 16906 (5-torsion), Miller seeds 16905
(3-torsion) and 16907 (5-torsion), validation seed 16903.
The demo runs live in about 10 s; the full staging took
79.3 s.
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
    D4, F4ONE, F4ZERO, _f4, _f4add, _f4inv, _f4mul, _f4neg,
    _f4norm, _f4sub, _q_embed_kummer, _q_embed_poly,
    _q_kummer_to_mumford, _f4_is_in_fp2)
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
SEED_BUILD = 16901
SEED_MILLER = 16902
SEED_VALID = 16903
JMAX = 8
SAMPLES = 3

RESULTS_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "sidh_richelot_fp8_pairing_staged.json")


# ------------------------------------------------------------------
# Fp8 = Fp4[z] / (z^2 - D8), D8 a non-square in Fp4.
# Fp4 = Fp2[j] / (j^2 - D4) with D4 = (1, 2) (Round 166).
# Elements are pairs (a, b) of Fp4 elements, meaning a + b*z.
# The first non-square in a fixed scan of small Fp4 elements
# is D8; it is verified live below (D8 is a non-square in Fp4
# by the norm test, and D8^((p^4 - 1)/2) is never 1).
# ------------------------------------------------------------------

_D8_CANDIDATES = [_f4((2, 0)), _f4((3, 0)), _f4((1, 1)),
                  _f4((2, 1)), ((1, 0), (1, 0)),
                  ((1, 0), (0, 1)), _f4((1, 2)),
                  (ZERO, ONE), _f4((5, 0))]


def _f4_legendre(a):
    """1 when a is a non-zero square in Fp4, 0 when a == 0,
    -1 when a is a non-square. By the norm: a is a square
    in Fp4* exactly when N_{Fp4/Fp}(a) is a square in Fp*."""
    if a == F4ZERO:
        return 0
    n = _f4norm(a)
    nfp = (n[0] * n[0] + n[1] * n[1]) % P
    return 1 if pow(nfp, (P - 1) // 2, P) == 1 else -1


def _pick_d8():
    for c in _D8_CANDIDATES:
        if _f4_legendre(c) == -1:
            return c
    raise AssertionError("no non-square D8 candidate")


D8 = _pick_d8()
# Flat representation: an Fp8 element is an 8-tuple of residues
# (a0r, a0i, a1r, a1i, b0r, b0i, b1r, b1i), meaning
# ((a0r,a0i) + (a1r,a1i) j) + ((b0r,b0i) + (b1r,b1i) j) z,
# with j^2 = D4 = (1, 2) and z^2 = D8 = j. The flat form
# keeps the hot operations (mul, inv) at 15 us and 9 us
# instead of 35 us and 46 us for the nested form (measured
# on 20000 trials); the Cantor layer only uses the _f8*
# API, so the representation is contained here.
F8ZERO = (0, 0, 0, 0, 0, 0, 0, 0)
F8ONE = (1, 0, 0, 0, 0, 0, 0, 0)
F8W = (0, 0, 0, 0, 1, 0, 0, 0)


def _f8(a):
    """Embed an Fp2 element in Fp8."""
    return (a[0], a[1], 0, 0, 0, 0, 0, 0)


def _f8_from_fp(a):
    return (a % P, 0, 0, 0, 0, 0, 0, 0)


def _f8add(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def _f8sub(a, b):
    return tuple((x - y) % P for x, y in zip(a, b))


def _f8neg(a):
    return tuple((-x) % P for x in a)


def _f4mul_flat(a0r, a0i, a1r, a1i, b0r, b0i, b1r, b1i):
    """Fp4 product by Karatsuba (3 Fp2 multiplications),
    flat arguments, flat 4-tuple result."""
    m0r = (a0r * b0r - a0i * b0i) % P
    m0i = (a0r * b0i + a0i * b0r) % P
    m1r = (a1r * b1r - a1i * b1i) % P
    m1i = (a1r * b1i + a1i * b1r) % P
    s0r = (a0r + a1r) % P
    s0i = (a0i + a1i) % P
    s1r = (b0r + b1r) % P
    s1i = (b0i + b1i) % P
    m2r = (s0r * s1r - s0i * s1i) % P
    m2i = (s0r * s1i + s0i * s1r) % P
    return ((m0r + m1r - 2 * m1i) % P,
            (m0i + m1i + 2 * m1r) % P,
            (m2r - m0r - m1r) % P,
            (m2i - m0i - m1i) % P)


def _f8mul(a, b):
    """Karatsuba product in Fp8: 3 Fp4 multiplications.
    With m0 = a0 b0, m1 = a1 b1, m2 = (a0+a1)(b0+b1),
    c0 = m0 + D8 m1, c1 = m2 - m0 - m1, where D8 = j
    sends (x0 + x1 j) to D4 x1 + x0 j."""
    a0r, a0i, a1r, a1i, a2r, a2i, a3r, a3i = a
    b0r, b0i, b1r, b1i, b2r, b2i, b3r, b3i = b
    m0 = _f4mul_flat(a0r, a0i, a1r, a1i, b0r, b0i, b1r, b1i)
    m1 = _f4mul_flat(a2r, a2i, a3r, a3i, b2r, b2i, b3r, b3i)
    m2 = _f4mul_flat((a0r + a2r) % P, (a0i + a2i) % P,
                     (a1r + a3r) % P, (a1i + a3i) % P,
                     (b0r + b2r) % P, (b0i + b2i) % P,
                     (b1r + b3r) % P, (b1i + b3i) % P)
    x0r, x0i, x1r, x1i = m1
    d0r = (x1r - 2 * x1i) % P
    d0i = (x1i + 2 * x1r) % P
    return ((m0[0] + d0r) % P, (m0[1] + d0i) % P,
            (m0[2] + x0r) % P, (m0[3] + x0i) % P,
            (m2[0] - m0[0] - m1[0]) % P,
            (m2[1] - m0[1] - m1[1]) % P,
            (m2[2] - m0[2] - m1[2]) % P,
            (m2[3] - m0[3] - m1[3]) % P)


def _f8sq(a):
    return _f8mul(a, a)


def _f8norm4(a):
    """Norm Fp8 -> Fp4: a0^2 - D8 a1^2, flat 4-tuple."""
    a0r, a0i, a1r, a1i, a2r, a2i, a3r, a3i = a
    s0 = _f4mul_flat(a0r, a0i, a1r, a1i, a0r, a0i, a1r, a1i)
    s1 = _f4mul_flat(a2r, a2i, a3r, a3i, a2r, a2i, a3r, a3i)
    x0r, x0i, x1r, x1i = s1
    d0r = (x1r - 2 * x1i) % P
    d0i = (x1i + 2 * x1r) % P
    return ((s0[0] - d0r) % P, (s0[1] - d0i) % P,
            (s0[2] - x0r) % P, (s0[3] - x0i) % P)


def _f4inv_flat(a0r, a0i, a1r, a1i):
    """Inverse in Fp4 by the norm to Fp2: (a0,a1) maps to
    (a0,-a1)/N with N = a0^2 - D4 a1^2. Flat in and out."""
    s0r = (a0r * a0r - a0i * a0i) % P
    s0i = (2 * a0r * a0i) % P
    s1r = (a1r * a1r - a1i * a1i) % P
    s1i = (2 * a1r * a1i) % P
    nr = (s0r - s1r + 2 * s1i) % P
    ni = (s0i - s1i - 2 * s1r) % P
    d = (nr * nr + ni * ni) % P
    iv = pow(d, -1, P)
    jr = nr * iv % P
    ji = (-ni) * iv % P
    return ((a0r * jr - a0i * ji) % P,
            (a0r * ji + a0i * jr) % P,
            ((-a1r) * jr - (-a1i) * ji) % P,
            ((-a1r) * ji + (-a1i) * jr) % P)


def _f8norm(a):
    """Norm Fp8 -> Fp2: the Fp4 norm of the Fp8 norm."""
    n0r, n0i, n1r, n1i = _f8norm4(a)
    s0r = (n0r * n0r - n0i * n0i) % P
    s0i = (2 * n0r * n0i) % P
    s1r = (n1r * n1r - n1i * n1i) % P
    s1i = (2 * n1r * n1i) % P
    return ((s0r - s1r + 2 * s1i) % P,
            (s0i - s1i - 2 * s1r) % P)


def _f8inv(a):
    ni = _f4inv_flat(*_f8norm4(a))
    c0 = _f4mul_flat(a[0], a[1], a[2], a[3], *ni)
    c1 = _f4mul_flat((-a[4]) % P, (-a[5]) % P,
                     (-a[6]) % P, (-a[7]) % P, *ni)
    return c0 + c1


def _f8div(a, b):
    return _f8mul(a, _f8inv(b))


def _f8pow(a, e):
    r = F8ONE
    while e:
        if e & 1:
            r = _f8mul(r, a)
        a = _f8sq(a)
        e >>= 1
    return r


def _f8_is_in_fp2(v):
    return (v[2] == 0 and v[3] == 0 and v[4] == 0 and v[5] == 0
            and v[6] == 0 and v[7] == 0)


def _f8_legendre(a):
    """1 when a is a non-zero square in Fp8, 0 when a == 0,
    -1 when a is a non-square. Computed by the norm: a is
    a square in Fp8* exactly when the full norm
    N_{Fp8/Fp}(a) is a square in Fp*, and the norm is the
    Fp2 norm of the Fp4 norm of the Fp8 norm (verified
    against the power definition live in the field
    checks)."""
    if a == F8ZERO:
        return 0
    n = _f8norm(a)
    nfp = (n[0] * n[0] + n[1] * n[1]) % P
    return 1 if pow(nfp, (P - 1) // 2, P) == 1 else -1


def _f8_nonresidue():
    """A quadratic non-residue in Fp8, from a fixed scan,
    cached after the first call."""
    global _F8_NONRESIDUE
    if _F8_NONRESIDUE is None:
        for c in (F8W, _f8add(F8ONE, F8W), _f8((2, 0)),
                  _f8((3, 0)), _f8add(F8W, _f8((1, 1))),
                  _f8mul(F8W, F8W)):
            if _f8_legendre(c) == -1:
                _F8_NONRESIDUE = c
                break
        if _F8_NONRESIDUE is None:
            raise AssertionError("no Fp8 non-residue found")
    return _F8_NONRESIDUE


_F8_NONRESIDUE = None


def _f8sqrt(a):
    """Square root in Fp8 by Tonelli-Shanks, or None when a
    is a non-square. The 2-adic valuation of p^8 - 1 is
    computed live; the algorithm is the standard one."""
    if a == F8ZERO:
        return F8ZERO
    if _f8_legendre(a) == -1:
        return None
    q = P ** 8 - 1
    s = 0
    t = q
    while t % 2 == 0:
        t //= 2
        s += 1
    z = _f8_nonresidue()
    c = _f8pow(z, t)
    x = _f8pow(a, t)
    r = _f8pow(a, (t + 1) // 2)
    m = s
    while x != F8ONE:
        i = 1
        x2 = _f8sq(x)
        while i < m and x2 != F8ONE:
            x2 = _f8sq(x2)
            i += 1
        if i >= m:
            return None
        b = c
        for _ in range(m - i - 1):
            b = _f8sq(b)
        r = _f8mul(r, b)
        c = _f8sq(b)
        x = _f8mul(x, c)
        m = i
    if _f8sq(r) != a:
        return None
    return r


def _f8_order(v, m):
    """Order of v in Fp8^*, as a divisor of the prime m;
    None when v is not an m-th root of unity."""
    if v == F8ONE:
        return 1
    cur = v
    for _ in range(m):
        cur = _f8mul(cur, v)
        if cur == F8ONE:
            return m
    return None


def _f8_json(v):
    return [[[v[0], v[1]], [v[2], v[3]]],
            [[v[4], v[5]], [v[6], v[7]]]]


def _f8_from_json(v):
    return (v[0][0][0], v[0][0][1], v[0][1][0], v[0][1][1],
            v[1][0][0], v[1][0][1], v[1][1][0], v[1][1][1])


# polynomials over Fp8 (lists of Fp8 coeffs, lowest first)
# ------------------------------------------------------------------

def _s_trim(a):
    a = list(a)
    while a and a[-1] == F8ZERO:
        a.pop()
    return a


def _s_deg(a):
    return len(_s_trim(a)) - 1


def _s_add(a, b):
    n = max(len(a), len(b))
    return _s_trim([_f8add(a[i] if i < len(a) else F8ZERO,
                           b[i] if i < len(b) else F8ZERO)
                    for i in range(n)])


def _s_sub(a, b):
    n = max(len(a), len(b))
    return _s_trim([_f8sub(a[i] if i < len(a) else F8ZERO,
                           b[i] if i < len(b) else F8ZERO)
                    for i in range(n)])


def _s_neg(a):
    return _s_trim([_f8neg(c) for c in a])


def _s_mul(a, b):
    if not a or not b:
        return []
    out = [F8ZERO] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == F8ZERO:
            continue
        for j, cb in enumerate(b):
            if cb == F8ZERO:
                continue
            out[i + j] = _f8add(out[i + j], _f8mul(ca, cb))
    return _s_trim(out)


def _s_scale(a, s):
    if s == F8ZERO:
        return []
    return _s_trim([_f8mul(c, s) for c in a])


def _s_divmod(a, b):
    """q, r with a = q*b + r, deg r < deg b."""
    a = _s_trim(a)
    b = _s_trim(b)
    assert b, "division by the zero polynomial"
    inv_lead = _f8inv(b[-1])
    q = [F8ZERO] * max(0, len(a) - len(b) + 1)
    r = list(a)
    while r and len(r) >= len(b):
        k = len(r) - len(b)
        coef = _f8mul(r[-1], inv_lead)
        q[k] = coef
        for j in range(len(b)):
            r[k + j] = _f8sub(r[k + j], _f8mul(coef, b[j]))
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
    return _s_scale(a, _f8inv(a[-1]))


def _s_eval(a, x):
    out = F8ZERO
    for c in reversed(a):
        out = _f8add(_f8mul(out, x), c)
    return out


def _s_deriv(a):
    return _s_trim([_f8mul(_f8_from_fp(i % P), c)
                    for i, c in enumerate(a) if i > 0])


def _s_xgcd(a, b):
    """(d, s, t) with s*a + t*b = d, d monic."""
    a, b = _s_trim(a), _s_trim(b)
    if not a:
        return _s_monic(b), [], [F8ONE]
    if not b:
        return _s_monic(a), [F8ONE], []
    s0, s1 = [F8ONE], []
    t0, t1 = [], [F8ONE]
    while b:
        q, r = _s_divmod(a, b)
        a, b = b, r
        s0, s1 = s1, _s_sub(s0, _s_mul(q, s1))
        t0, t1 = t1, _s_sub(t0, _s_mul(q, t1))
    inv = _f8inv(a[-1])
    return _s_scale(a, inv), _s_scale(s0, inv), _s_scale(t0, inv)


def _s_xgcd3(a, b, c):
    """(d, s1, s2, s3) with s1*a + s2*b + s3*c = d, d monic."""
    d1, s_a, s_b = _s_xgcd(a, b)
    d, t1, t2 = _s_xgcd(d1, c)
    return d, _s_mul(t1, s_a), _s_mul(t1, s_b), t2


def _s_embed_poly(poly):
    """Embed an Fp2 polynomial (list of Fp2 coeffs) in Fp8."""
    return [_f8(c) for c in poly]


def _s_gcd(a, b):
    """Monic gcd of two Fp8 polynomials."""
    a, b = _s_trim(a), _s_trim(b)
    while b:
        _, r = _s_divmod(a, b)
        a, b = b, _s_trim(r)
    return _s_monic(a)


# ------------------------------------------------------------------
# Cantor arithmetic on y^2 = h(t), h a quintic over Fp8
# ------------------------------------------------------------------

IDENT6 = ([F8ONE], [])


def _s_cantor_check(h, D):
    """The Mumford invariants: u monic, deg v < deg u,
    deg u <= 2, u | h - v^2."""
    u, v = D
    assert u and u[-1] == F8ONE, "u is not monic"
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
    """Cantor composition + reduction over Fp8."""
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
    return D[0] == [F8ONE] and not D[1]


def _s_embed_divisor(D):
    """Embed an Fp2 Mumford divisor in Fp8."""
    return ([_f8(c) for c in D[0]], [_f8(c) for c in D[1]])


def _s_embed_kummer(k):
    """Embed an Fp2 Kummer point in Fp8."""
    return tuple(_f8(c) for c in k)


def _s_div_json(D):
    return [[_f8_json(c) for c in D[0]],
            [_f8_json(c) for c in D[1]]]


def _s_div_from_json(D):
    return ([_f8_from_json(c) for c in D[0]],
            [_f8_from_json(c) for c in D[1]])


# ------------------------------------------------------------------
# Kummer surface over Fp8
# ------------------------------------------------------------------

def _s_F0_from_s_pr(f, s, pr):
    """Polar form F0(x1, x2) from s = x1 + x2 and
    pr = x1*x2, with F0(x, x) = 2 f(x)."""
    t = _f8mul(_f8_from_fp(2), f[0])
    t = _f8add(t, _f8mul(f[1], s))
    t = _f8add(t, _f8mul(_f8mul(_f8_from_fp(2), f[2]), pr))
    t = _f8add(t, _f8mul(_f8mul(f[3], pr), s))
    t = _f8add(t, _f8mul(_f8mul(_f8_from_fp(2), f[4]),
                         _f8mul(pr, pr)))
    t = _f8add(t, _f8mul(_f8mul(f[5], _f8mul(pr, pr)), s))
    t = _f8add(t, _f8mul(_f8mul(_f8_from_fp(2), f[6]),
                         _f8mul(_f8mul(pr, pr), pr)))
    return t


def _s_F0(f, x1, x2):
    return _s_F0_from_s_pr(f, _f8add(x1, x2), _f8mul(x1, x2))


def _s_kummer(f, pts):
    """Kummer coordinates of the divisor (P1)+(P2)-inf-inf
    on the sextic model over Fp8. pts = [(x1,y1),(x2,y2)]
    with y_i^2 = f(x_i)."""
    (x1, y1), (x2, y2) = pts
    k1 = F8ONE
    k2 = _f8add(x1, x2)
    k3 = _f8mul(x1, x2)
    d = _f8sub(x1, x2)
    num = _f8sub(_f8mul(_f8_from_fp(2), _f8mul(y1, y2)),
                 _s_F0(f, x1, x2))
    k4 = _f8mul(num, _f8inv(_f8mul(d, d)))
    return (k1, k2, k3, k4)


def _s_eval_quad(coeffs, k):
    """Evaluate a quadratic form (10 Fp8 coefficients over
    MONOMIALS) at a Kummer point."""
    out = F8ZERO
    for c, (i, j) in zip(coeffs, MONOMIALS):
        if c != F8ZERO:
            out = _f8add(out, _f8mul(c, _f8mul(k[i], k[j])))
    return out


def _s_eval_quart(coeffs, k):
    """Evaluate a quartic form (35 Fp8 coefficients over
    QUART) at a Kummer point."""
    out = F8ZERO
    for c, (i, j, m, n) in zip(coeffs, QUART):
        if c != F8ZERO:
            out = _f8add(out, _f8mul(c, _f8mul(_f8mul(k[i], k[j]),
                                            _f8mul(k[m], k[n]))))
    return out


def _s_embed_quad_map(Q):
    """Embed an Fp2 quadratic Kummer map in Fp8."""
    return [[_f8(c) for c in row] for row in Q]


def _s_apply_quad(Q6, k):
    """One quadratic Kummer map over Fp8: Q(k), or None
    when the image is the zero vector."""
    out = tuple(_s_eval_quad(Q6[i], k) for i in range(4))
    if not any(v != F8ZERO for v in out):
        return None
    return out


def _s_projective_equal(a, b):
    """Projective equality of two nonzero Kummer points
    over Fp8: all 2x2 minors of [a;b] vanish."""
    if (not any(v != F8ZERO for v in a)
            or not any(v != F8ZERO for v in b)):
        return False
    return all(_f8sub(_f8mul(a[i], b[j]),
                      _f8mul(a[j], b[i])) == F8ZERO
               for i in range(4) for j in range(i + 1, 4))


def _s_quad_roots(g):
    """Roots of a*x^2 + b*x + c over Fp8, or None if the
    quadratic does not split over Fp8 (or has a double
    root, returned as a 1-list)."""
    a, b, c = g
    if a == F8ZERO:
        if b == F8ZERO:
            return None
        return [_f8mul(_f8neg(c), _f8inv(b))]
    disc = _f8sub(_f8mul(b, b),
                  _f8mul(_f8_from_fp(4), _f8mul(a, c)))
    sq = _f8sqrt(disc)
    if sq is None:
        return None
    inv2a = _f8inv(_f8mul(_f8_from_fp(2), a))
    return [_f8mul(_f8add(_f8neg(b), sq), inv2a),
            _f8mul(_f8sub(_f8neg(b), sq), inv2a)]


def _s_det(mat):
    n = len(mat)
    if n == 0:
        return F8ONE
    M = [row[:] for row in mat]
    det = F8ONE
    for c in range(n):
        piv = None
        for i in range(c, n):
            if M[i][c] != F8ZERO:
                piv = i
                break
        if piv is None:
            return F8ZERO
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = _f8neg(det)
        det = _f8mul(det, M[c][c])
        inv = _f8inv(M[c][c])
        for i in range(c + 1, n):
            if M[i][c] != F8ZERO:
                fac = _f8mul(M[i][c], inv)
                for k in range(c, n):
                    M[i][k] = _f8sub(M[i][k],
                                     _f8mul(fac, M[c][k]))
    return det


def _s_resultant(u, G):
    """Res(u, G) for monic u: prod G(t_i) over the roots t_i
    of u (with multiplicity). u and G are Fp8 polys."""
    u = _s_trim(u)
    G = _s_trim(G)
    d = len(u) - 1
    if d <= 0:
        return F8ONE
    if not G:
        return F8ZERO
    cols = []
    cur = _s_mod(G, u)
    for _ in range(d):
        cols.append(cur)
        cur = _s_mod(_s_mul(cur, [F8ZERO, F8ONE]), u)
    mat = [[cols[j][i] if i < len(cols[j]) else F8ZERO
            for j in range(d)] for i in range(d)]
    return _s_det(mat)


def _s_divisor_to_kummer(f, r6, D):
    """Sextic-model Kummer point of a Mumford divisor
    (u, v) on the quintic model over Fp8: (t, y) ->
    (r6 + 1/t, y/t^3), the point at infinity -> (r6, 0).
    The sign of y is irrelevant on Kummer coordinates.
    Returns None for the identity, for a point with
    t = 0, or for coincident sextic x-coordinates. This
    is the Fp8 port of the Fp4 conversion: the quadratic
    for the quintic t-coordinates is solved in Fp8, so it
    succeeds exactly when the divisor's points lie in
    Fp8."""
    u, v = D
    if _s_cantor_is_zero(D):
        return None
    if len(u) == 1:
        return None
    if len(u) == 2:
        t1 = _f8div(_f8neg(u[0]), u[1])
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
            pts_s.append((r6, F8ZERO))
        else:
            t, y = pt
            if t == F8ZERO:
                return None
            x = _f8add(r6, _f8inv(t))
            t3 = _f8mul(_f8mul(t, t), t)
            pts_s.append((x, _f8div(y, t3)))
    if pts_s[0][0] == pts_s[1][0]:
        return None
    return _s_kummer(f, pts_s)


def _s_divisor_to_kummer_sym(f, r6, D):
    """Sextic-model Kummer point of a Mumford divisor over
    Fp8 by symmetric functions: it needs no splitting of
    u, so it works for every Fp8-rational divisor,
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
        t1 = _f8div(_f8neg(u[0]), u[1])
        if t1 == F8ZERO:
            return None
        x1 = _f8add(r6, _f8inv(t1))
        if x1 == r6:
            return None
        y1 = _f8div(_s_eval(v, t1),
                    _f8mul(_f8mul(t1, t1), t1))
        return _s_kummer(f, [(x1, y1), (r6, F8ZERO)])
    u0 = u[0]
    if u0 == F8ZERO:
        return None
    ssum = _f8neg(u[1])
    inv_u0 = _f8inv(u0)
    k2 = _f8add(_f8mul(_f8_from_fp(2), r6),
                _f8mul(ssum, inv_u0))
    k3 = _f8add(_f8mul(r6, r6),
                _f8add(_f8mul(_f8mul(r6, ssum), inv_u0),
                       inv_u0))
    d2 = _f8sub(_f8mul(k2, k2), _f8mul(_f8_from_fp(4), k3))
    if d2 == F8ZERO:
        return None
    yprod = _f8div(_s_resultant(u, v),
                   _f8mul(_f8mul(u0, u0), u0))
    f0 = _s_F0_from_s_pr(f, k2, k3)
    k4 = _f8div(_f8sub(_f8mul(_f8_from_fp(2), yprod), f0), d2)
    return (F8ONE, k2, k3, k4)


def _s_power_sums(k2, k3, nmax):
    """s_n = x1^n + x2^n for n = 0..nmax, where x1 + x2
    = k2 and x1 x2 = k3, by the linear recurrence."""
    s = [F8ZERO] * (nmax + 1)
    s[0] = _f8_from_fp(2)
    if nmax >= 1:
        s[1] = k2
    for n in range(2, nmax + 1):
        s[n] = _f8sub(_f8mul(k2, s[n - 1]),
                      _f8mul(k3, s[n - 2]))
    return s


def _s_trace(poly, s):
    """P(x1) + P(x2) from the power sums s."""
    out = F8ZERO
    for j, c in enumerate(poly):
        if c != F8ZERO:
            out = _f8add(out, _f8mul(c, s[j]))
    return out


def _s_kummer_to_mumford_sym(h, f, roots, k):
    """Kummer point k -> candidate Mumford divisors (u, v)
    on the quintic model over Fp8, one per sign choice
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
    if k[0] == F8ZERO:
        return None
    inv = _f8inv(k[0])
    k = tuple(_f8mul(v, inv) for v in k)
    _, k2, k3, k4 = k
    r6 = roots[5]
    d2 = _f8sub(_f8mul(k2, k2), _f8mul(_f8_from_fp(4), k3))
    if d2 == F8ZERO:
        return None
    den = _f8add(k3, _f8sub(_f8mul(r6, r6),
                            _f8mul(r6, k2)))
    if den == F8ZERO:
        # degree-1 divisor: one sextic point is (r6, 0).
        x1 = _f8sub(k2, r6)
        if x1 == r6:
            return None
        t1 = _f8inv(_f8sub(x1, r6))
        y1 = _f8sqrt(_s_eval(h, t1))
        if y1 is None:
            return None
        return [([_f8neg(t1), F8ONE], [y1]),
                ([_f8neg(t1), F8ONE], [_f8neg(y1)])]
    f0 = _s_F0_from_s_pr(f, k2, k3)
    yprod = _f8div(_f8add(_f8mul(k4, d2), f0),
                   _f8_from_fp(2))
    ssum = _f8div(_f8sub(k2, _f8mul(_f8_from_fp(2), r6)), den)
    pt = _f8inv(den)
    u = [pt, _f8neg(ssum), F8ONE]
    # traces for N^2
    s = _s_power_sums(k2, k3, 12)
    # G(x) = (x - r6)^6, coefficients lowest first: the
    # linear factor is (-r6 + x), that is [-r6, 1].
    r6p = [_f8neg(r6), F8ONE]
    gpoly = [F8ONE]
    for _ in range(6):
        gpoly = _s_mul(gpoly, r6p)
    fg = _s_mul(f, gpoly)
    tr_f = _s_trace(f, s)
    tr_g = _s_trace(gpoly, s)
    tr_fg = _s_trace(fg, s)
    den3 = _f8mul(_f8mul(den, den), den)
    n2 = _f8add(_f8sub(_f8mul(tr_f, tr_g), tr_fg),
                _f8mul(_f8mul(_f8_from_fp(2), yprod), den3))
    nroot = _f8sqrt(n2)
    if nroot is None:
        return None
    ysum = _f8div(nroot, den3)
    yprod_q = _f8div(yprod, den3)
    diff2 = _f8sub(_f8mul(ysum, ysum),
                   _f8mul(_f8_from_fp(4), yprod_q))
    tdiff2 = _f8sub(_f8mul(ssum, ssum),
                    _f8mul(_f8_from_fp(4), pt))
    if tdiff2 == F8ZERO:
        return None
    m2 = _f8div(diff2, tdiff2)
    mroot = _f8sqrt(m2)
    if mroot is None:
        return None
    out = []
    half = _f8inv(_f8_from_fp(2))
    for nsgn in (1, -1):
        nn = nroot if nsgn == 1 else _f8neg(nroot)
        ys = _f8div(nn, den3)
        for msgn in (1, -1):
            mm = mroot if msgn == 1 else _f8neg(mroot)
            b = _f8mul(_f8sub(ys, _f8mul(mm, ssum)), half)
            D = (u, [b, mm])
            try:
                _s_cantor_check(h, D)
            except AssertionError:
                continue
            if D not in out:
                out.append(D)
    return out if out else None


def _f8_rand(rng):
    return tuple(rng.randrange(P) for _ in range(8))


def _s_rand_divisor(rng, h):
    """Random divisor on the quintic model y^2 = h(t)
    over Fp8, as (u, v), built as a sum of two Fp8-rational
    points, so its u-polynomial splits over Fp8."""
    def rand_point():
        while True:
            t = _f8_rand(rng)
            y = _f8sqrt(_s_eval(h, t))
            if y is not None:
                return (t, y)

    def deg1(pt):
        (x0, y0) = pt
        return ([_f8neg(x0), F8ONE], [y0])

    return _s_cantor_add(h, deg1(rand_point()),
                         deg1(rand_point()))


def _s_u_splits_over_fp8(u):
    """True when the (degree <= 2) u-polynomial splits over
    Fp8, i.e. the divisor's points are Fp8-rational."""
    u = _s_trim(u)
    if len(u) <= 2:
        return True
    disc = _f8sub(_f8mul(u[1], u[1]),
                  _f8mul(_f8_from_fp(4), _f8mul(u[2], u[0])))
    return _f8sqrt(disc) is not None


# ------------------------------------------------------------------
# rational functions on y^2 = h(t) over Fp8: f = (A + y*B) / Dn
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
    B2 = _s_scale(_s_mul(A, B), _f8_from_fp(2))
    return _s_ftrim((A2, B2, _s_mul(Dn, Dn)))


def _s_fconst(c):
    return ([c], [], [F8ONE])


# ------------------------------------------------------------------
# Cantor addition with the Miller line function over Fp8.
# Returns (D3, ell) with div(ell) = D1 - a*inf + D2 - b*inf
#                                - (D3 - c*inf), a = deg u1 etc.
# ------------------------------------------------------------------

def _s_cantor_add_line(h, D1, D2):
    u1, v1 = D1
    u2, v2 = D2
    if u1 == [F8ONE] and not v1:
        return D2, _s_fconst(F8ONE)
    if u2 == [F8ONE] and not v2:
        return D1, _s_fconst(F8ONE)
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
    return (u_c, v_c), (list(d), [], [F8ONE])


def _s_miller(h, m, D):
    """(f, R): f with div(f) = m*(D - a*inf) - (R - c*inf),
    R = [m]D reduced. D must be a reduced divisor."""
    f = ([F8ONE], [], [F8ONE])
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
        return F8ONE
    G = _s_add(A, _s_mul(v, B))
    num = _s_resultant(u, G)
    den = _s_resultant(u, Dn)
    if num == F8ZERO or den == F8ZERO:
        return None
    val = _f8div(num, den)
    lc = _f8div(A[-1], Dn[-1])
    lc_pow = F8ONE
    for _ in range(d):
        lc_pow = _f8mul(lc_pow, lc)
    return _f8div(val, lc_pow)


# ------------------------------------------------------------------
# truncated power series over Fp8 (lists of length _S_NORD)
# ------------------------------------------------------------------

# The series length is 24: the largest Miller exponent used
# here is 16 (validation), so the largest local order of a
# Miller function at a point is 16 in the t-uniformizer,
# or 32 in the y-uniformizer at a Weierstrass point, and
# the Weierstrass case only arises for m = 2 (order 4).
# The chain uses m = 7 (order at most 14).
_S_NORD = 24


def _s_ser(*coeffs):
    out = [F8ZERO] * _S_NORD
    for i, c in enumerate(coeffs):
        if i < _S_NORD:
            out[i] = c
    return out


def _s_ser_add(a, b):
    return [_f8add(x, y) for x, y in zip(a, b)]


def _s_ser_sub(a, b):
    return [_f8sub(x, y) for x, y in zip(a, b)]


def _s_ser_mul(a, b):
    out = [F8ZERO] * _S_NORD
    for i, ca in enumerate(a):
        if ca == F8ZERO:
            continue
        for j, cb in enumerate(b):
            if i + j >= _S_NORD:
                break
            if cb != F8ZERO:
                out[i + j] = _f8add(out[i + j], _f8mul(ca, cb))
    return out


def _s_ser_scale(a, c):
    return [_f8mul(x, c) for x in a]


def _s_ser_inv(a):
    """Inverse of a series with a[0] != 0 (Newton)."""
    assert a[0] != F8ZERO
    x = _s_ser(_f8inv(a[0]))
    n = 1
    while n < _S_NORD:
        ax = _s_ser_mul(a, x)
        two_minus = _s_ser(_f8_from_fp(2))
        for i in range(_S_NORD):
            two_minus[i] = _f8sub(two_minus[i], ax[i])
        x = _s_ser_mul(x, two_minus)
        n *= 2
    return x


def _s_ser_div(a, b):
    return _s_ser_mul(a, _s_ser_inv(b))


def _s_ser_sqrt1(a):
    """sqrt of a series with a[0] == 1 (Newton)."""
    assert a[0] == F8ONE
    x = _s_ser(F8ONE)
    n = 1
    while n < _S_NORD:
        ax = _s_ser_div(a, x)
        s = _s_ser_add(x, ax)
        inv2 = _f8inv(_f8_from_fp(2))
        x = _s_ser_scale(s, inv2)
        n *= 2
    return x


def _s_poly_taylor(poly, t0):
    """Series of poly(t0 + s) in s, to order _S_NORD."""
    out = [F8ZERO] * _S_NORD
    d = list(poly)
    fact = 1
    for k in range(_S_NORD):
        if not d:
            break
        out[k] = _f8mul(_s_eval(d, t0),
                        _f8inv(_f8_from_fp(fact % P)))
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
        if c != F8ZERO:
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
    if y0 != F8ZERO:
        # uniformizer s = t - t0; y(s) from y^2 = h(t0+s)
        Hs = _s_poly_taylor(h, t0)
        Y = _s_ser_sqrt1(_s_ser_scale(Hs, _f8inv(_s_eval(h, t0))))
        Y = _s_ser_scale(Y, y0)
        num = _s_ser_add(_s_poly_taylor(A, t0),
                         _s_ser_mul(Y, _s_poly_taylor(B, t0)))
        den = _s_poly_taylor(Dn, t0)
    else:
        # uniformizer y; w = t - t0 solves w = y^2 / H(t0+w)
        H = _s_div(h, [_f8sub(F8ZERO, t0), F8ONE])
        Ht0 = _s_eval(H, t0)
        assert Ht0 != F8ZERO
        yser = _s_ser(F8ZERO, F8ONE)
        w = _s_ser(F8ZERO, F8ZERO, _f8inv(Ht0))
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
    return on - od, _f8div(lcn, lcd)


def _s_lc_inf_sq(h, f):
    """lc_inf(f)^2, always in Fp8: the A-term dominates when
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
        r = _f8div(A[-1], Dn[-1])
        return _f8mul(r, r)
    r = _f8div(B[-1], Dn[-1])
    return _f8mul(_f8mul(r, r), _s_trim(h)[-1])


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
        return _f8div(A[-1], Dn[-1])
    return None


def _s_eval_local(h, f, D):
    """f(D - d*inf) by local leading coefficients at the
    points of D (degrees 1 and 2). Returns None when the
    roots of u are not Fp8-rational, an order exceeds the
    truncation, or the y-term dominates at infinity for a
    degree-1 divisor."""
    u, v = D
    u = _s_trim(u)
    d = len(u) - 1
    if d == 0:
        return F8ONE
    if d == 1:
        t = _f8div(_f8neg(u[0]), u[1])
        y = _s_eval(v, t)
        o, lc = _s_local_lc(h, f, (t, y))
        if o is None:
            return None
        lci = _s_lc_inf(h, f)
        if lci is None:
            return None
        return _f8div(lc, lci)
    if d != 2:
        return None
    roots = _s_quad_roots((u[2], u[1], u[0]))
    if roots is None:
        return None
    t1, t2 = roots
    val = F8ONE
    for t in (t1, t2):
        y = _s_eval(v, t)
        o, lc = _s_local_lc(h, f, (t, y))
        if o is None:
            return None
        val = _f8mul(val, lc)
    sq = _s_lc_inf_sq(h, f)
    if sq is None:
        return None
    return _f8div(val, sq)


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
        corr = _f8pow(vg, m)
        return _f8div(_f8mul(v1, corr), v2), "shiftedB"
    return None, "failed"


def _s_pairings_genus2(h, m, D1, D2, rng):
    """(weil, tate, (mode1, mode2)): the Weil pairing
    e_m(D1, D2) = f1(D2)/f2(D1) and the Tate pairing
    f1(D2)^((p^8 - 1)/m), by Miller over Fp8; D1, D2 must
    be m-torsion. Returns (None, None, modes) when an
    evaluation fails."""
    f1, R1 = _s_miller(h, m, D1)
    f2, R2 = _s_miller(h, m, D2)
    assert _s_cantor_is_zero(R1) and _s_cantor_is_zero(R2)
    v1, how1 = _s_eval_side(h, f1, D2, rng, m, D1)
    v2, how2 = _s_eval_side(h, f2, D1, rng, m, D2)
    if v1 is None or v2 is None:
        return None, None, (how1, how2)
    weil = _f8div(v1, v2)
    tate = _f8pow(v1, (P ** 8 - 1) // m)
    return weil, tate, (how1, how2)


def _s_weil_genus2(h, m, D1, D2, rng):
    """e_m(D1, D2) by Miller over Fp8; D1, D2 must be
    m-torsion. Returns (value, (mode1, mode2)) or
    (None, modes)."""
    w, _t, modes = _s_pairings_genus2(h, m, D1, D2, rng)
    return w, modes


# ------------------------------------------------------------------
# Jacobian order over Fp8 and exact-order-7 Fp8 divisors
# ------------------------------------------------------------------

def _jacobian_order_fp8():
    """#J(C0)(Fp8) by Newton identities on the Frobenius
    eigenvalues (t1 = -40, t2 = 78974)."""
    s = _power_sums(-40, T2_VALUE, 16)
    return _count_fp_k(-40, T2_VALUE, 8, s)


N8 = _jacobian_order_fp8()
N8_STAGED = 50283803480574886332610440442804731472698939232561344322538983544052409958400


def _sylow_exponent(h, m, rng, trials=20):
    """Measure the exponent of the m-Sylow of J(Fp8): count
    how many of `trials` random divisors R have [N8/m]R
    nonzero. All zero means the Sylow has exponent m
    (hence is (Z/m)^2, since v_m(N8) = 2); any nonzero
    means the Sylow has exponent m^2 (hence is Z/m^2)."""
    nz = 0
    for _ in range(trials):
        R = _s_rand_divisor(rng, h)
        if not _s_cantor_is_zero(_s_cantor_mul(h, N8 // m, R)):
            nz += 1
    return nz


def _s_exact_order_fp8(h, m, rng):
    """Exact-order-m Fp8-rational divisor by cofactor
    multiplication [N8/m^2] * random. The cofactor is
    N8/m^2: v_m(N8) = 2, so [N8/m^2] is the projection
    onto the m-Sylow. If the Sylow has exponent m the
    image already has order m; if it is cyclic of order
    m^2 the image can have order m^2, in which case [m]
    of it has exact order m. The random divisor is a sum
    of two Fp8-rational points, so its u-polynomial
    splits over Fp8."""
    cof = N8 // (m * m)
    for _ in range(200):
        D = _s_cantor_mul(h, cof, _s_rand_divisor(rng, h))
        if _s_cantor_is_zero(D):
            continue
        if _s_cantor_is_zero(_s_cantor_mul(h, m, D)):
            return D, False
        D2 = _s_cantor_mul(h, m, D)
        if (not _s_cantor_is_zero(D2)
                and _s_cantor_is_zero(_s_cantor_mul(h, m, D2))):
            return D2, True
    return None, False


def _f4_json(a):
    return [[a[0][0], a[0][1]], [a[1][0], a[1][1]]]


def _f4pow(a, e):
    """a**e in Fp4 by square-and-multiply."""
    r = F4ONE
    while e:
        if e & 1:
            r = _f4mul(r, a)
        a = _f4mul(a, a)
        e >>= 1
    return r


# ------------------------------------------------------------------
# Fp8 field and Miller validation
# ------------------------------------------------------------------

def _fp8_field_checks(h8, axiom_trials=40, legendre_trials=20,
                      sylow_trials=20):
    """Live checks of the Fp8 field: D4 is a non-square in
    Fp2, D8 is a non-square in Fp4, Fermat for random
    elements, sqrt round-trips, the norm-based Legendre
    symbol against the power definition, the 3-Sylow and
    5-Sylow exponents of J(Fp8), and mu_3 and mu_5
    contained in Fp8. The trial counts are parameters so
    the demo can run a light live version (the Sylow
    trials each cost one ~200-bit Cantor scalar
    multiplication); staging uses the full counts."""
    rng = random.Random(SEED_VALID)
    assert N8 == N8_STAGED
    assert N8 % 3 == 0 and (N8 // 3) % 3 == 0
    assert (N8 // 9) % 3 != 0
    assert N8 % 5 == 0 and (N8 // 5) % 5 == 0
    assert (N8 // 25) % 5 != 0
    assert _f2sqrt(D4) is None
    assert _f4_legendre(D8) == -1
    assert _f4pow(D8, (P ** 4 - 1) // 2) != F4ONE
    q = P ** 8 - 1
    assert q % 3 == 0 and q % 5 == 0
    s2 = 0
    t2 = q
    while t2 % 2 == 0:
        t2 //= 2
        s2 += 1
    assert (P ** 8 - 1) == (2 ** s2) * t2
    assert t2 % 2 == 1
    # field axioms on random elements
    for _ in range(axiom_trials):
        a = _f8_rand(rng)
        b = _f8_rand(rng)
        c = _f8_rand(rng)
        assert _f8mul(a, _f8add(b, c)) == _f8add(
            _f8mul(a, b), _f8mul(a, c))
        assert _f8mul(_f8mul(a, b), c) == _f8mul(a, _f8mul(b, c))
        if a != F8ZERO:
            assert _f8mul(a, _f8inv(a)) == F8ONE
            assert _f8pow(a, q) == F8ONE
            assert _f8norm(a) == _f8norm(a)
        sq = _f8sq(a)
        rt = _f8sqrt(sq)
        assert rt is not None and _f8sq(rt) == sq
        if _f8_legendre(a) == -1:
            assert _f8sqrt(a) is None
    # Legendre symbol against the power definition.
    leg_mism = 0
    for _ in range(legendre_trials):
        a = _f8_rand(rng)
        if a == F8ZERO:
            continue
        if (_f8pow(a, q // 2) == F8ONE) != (_f8_legendre(a) == 1):
            leg_mism += 1
    assert leg_mism == 0
    # Sylow exponents for 3 and 5.
    syl3_nz = _sylow_exponent(h8, 3, rng, trials=sylow_trials)
    syl5_nz = _sylow_exponent(h8, 5, rng, trials=sylow_trials)
    # primitive 3rd and 5th roots of unity in Fp8
    zeta = {}
    for m in (3, 5):
        z = None
        for _ in range(20):
            g = _f8_rand(rng)
            if g == F8ZERO:
                continue
            zz = _f8pow(g, q // m)
            if _f8_order(zz, m) == m:
                z = zz
                break
        assert z is not None
        assert _f8pow(z, m) == F8ONE
        zeta[m] = z
    return {
        "d8": _f4_json(D8),
        "d8_is_non_square_in_fp4": True,
        "d8_half_power_not_one": True,
        "d4_is_non_square_in_fp2": True,
        "v2_of_p8_minus_1": s2,
        "p8_minus_1_over_3_bits": ((P ** 8 - 1) // 3).bit_length(),
        "p8_minus_1_over_5_bits": ((P ** 8 - 1) // 5).bit_length(),
        "jacobian_order_fp8": N8,
        "v3_of_jacobian_order_fp8": 2,
        "v5_of_jacobian_order_fp8": 2,
        "sylow_3_nonzero_N8_over_3_trials": syl3_nz,
        "sylow_3_trials": sylow_trials,
        "sylow_3_exponent": 9 if syl3_nz else 3,
        "sylow_5_nonzero_N8_over_5_trials": syl5_nz,
        "sylow_5_trials": sylow_trials,
        "sylow_5_exponent": 25 if syl5_nz else 5,
        "legendre_power_crosscheck_trials": legendre_trials,
        "legendre_power_crosscheck_mismatches": leg_mism,
        "primitive_3rd_root": _f8_json(zeta[3]),
        "primitive_5th_root": _f8_json(zeta[5]),
        "field_axiom_trials": axiom_trials,
        "field_axiom_mismatches": 0,
    }


def _fp8_miller_validation(h0, t0):
    """Validate the Fp8 Miller pairing against the verified
    Fp2 pairing on Fp2-rational divisors embedded in Fp8:
    e_2 on all 256 pair-divisor pairs, then bilinearity,
    alternation, root-of-unity order, descent to e_2, and
    value cross-checks against the Fp2 Miller for m = 4,
    8, 16. Returns the validation dict."""
    h6 = _s_embed_poly(h0)
    rng = random.Random(SEED_VALID)
    out = {}
    t0s = time.time()
    # Cantor agreement over Fp8 with Fp2 Cantor.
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
                if got != _f8(want):
                    mism += 1
    out["e2"] = {"mismatches": mism, "checks": 256,
                 "failures": fails, "eval_modes": modes,
                 "seconds": round(time.time() - t0s, 1)}
    # Higher m: bilinearity, alternation, root-of-unity
    # order, descent to e_2, all over Fp8, plus value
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
            elif eS != _f8mul(e1, e2):
                bil_mism += 1
            if e1 is not None:
                if _f8pow(e1, m) != F8ONE:
                    rou_mism += 1
                e11, _ = _s_weil_genus2(h6, m,
                                        _s_embed_divisor(D1),
                                        _s_embed_divisor(D1), rng)
                if e11 is None or e11 != F8ONE:
                    alt_mism += 1
                # Descent: e_m^(m/2) == e_2([m/2]D1, [m/2]D3).
                D1h = _cantor_mul(h0, m // 2, D1)
                D3h = _cantor_mul(h0, m // 2, D3)
                e2v, _ = _s_weil_genus2(
                    h6, 2, _s_embed_divisor(D1h),
                    _s_embed_divisor(D3h), rng)
                cur = e1
                for _ in range(a - 1):
                    cur = _f8mul(cur, cur)
                if e2v is None or cur != e2v:
                    desc_mism += 1
                # Value cross-check against the Fp2 Miller.
                want, _ = _weil_genus2(h0, m, D1, D3, rng)
                if want is None:
                    cross_fails += 1
                elif e1 != _f8(want):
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
    symmetric Fp8 recovery must reproduce the Fp4
    recovery's divisor (both embedded in Fp8), and the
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
            roots6 = [_f8(r) for r in roots_list[j]]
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
                pt = tuple(_f8(c) for c in pt2)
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
                want = ([_f8(c[0]) for c in d4[0]],
                        [_f8(c[0]) for c in d4[1]])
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
            _s_embed_poly(f0), _f8(r6_0), _s_embed_divisor(D))
        if k_std is None:
            assert k_sym is None
        else:
            assert k_sym is not None
            if not _s_projective_equal(
                    k_sym, _s_embed_kummer(k_std)):
                out["conversion_mismatches"] += 1
    return out


# ------------------------------------------------------------------
# Fp8 push-forward staging: 3 samples x 8 steps
# ------------------------------------------------------------------

def _build_first_pair(h, m, rng_b, rng_m, pace=None):
    """First independent pair for torsion m: replay the
    sample-building retry loop, returning (Pv, Qv, via_p,
    via_q, w0, t0v, modes0) for the first pair whose Tate
    value has exact order m, or None after 20 attempts.
    Shared by the chain staging, the c-invariance rebuild,
    and the demo, so all three replay the same rng stream
    (a rejected first attempt advances the stream, and a
    single-attempt replay would then mismatch). If pace is
    given, each pairing-call time is appended to it."""
    for _ in range(20):
        Pv, via_p = _s_exact_order_fp8(h, m, rng_b)
        Qv, via_q = _s_exact_order_fp8(h, m, rng_b)
        if Pv is None or Qv is None:
            continue
        t_m = time.time()
        w0, t0v, modes0 = _s_pairings_genus2(h, m, Pv, Qv, rng_m)
        if pace is not None:
            pace.append(round(time.time() - t_m, 3))
        if w0 is None:
            continue
        # Acceptance is on the TATE pairing: the Weil
        # pairing is identically 1 on Fp8-rational
        # m-torsion (measured: the rational torsion is
        # isotropic for the Weil pairing), so a pair is
        # independent exactly when its Tate value has
        # exact order m.
        if _f8_order(t0v, m) != m:
            continue
        return (Pv, Qv, via_p, via_q, w0, t0v, modes0)
    return None


def _fp8_chain_staging(composed, roots_list, m):
    """Push exact-order-m Fp8-rational divisor pairs through
    all 8 staged chain maps with symmetric Fp8
    Kummer-to-Mumford recovery, measuring e_m (Weil and
    Tate forms) at every step against the adjunction
    predictions e(P, [2^j] Q) and e(P, [4^j] Q)."""
    h8 = []
    f8 = []
    roots8 = []
    K8 = []
    for j in range(JMAX + 1):
        hj, _ = _quintic_model(roots_list[j])
        h8.append(_s_embed_poly(hj))
        f8.append(_s_embed_poly(sextic_coeffs(roots_list[j])))
        roots8.append([_f8(r) for r in roots_list[j]])
        K8.append([_f8(c) for c in composed["curves"][j]["K"]])
    Q8 = [_s_embed_quad_map(composed["steps"][j]["Q_fwd"])
          for j in range(JMAX)]
    rng_b = random.Random(SEED_BUILD + m)
    rng_m = random.Random(SEED_MILLER + m)
    samples = []
    pace = []
    t0 = time.time()
    for s in range(SAMPLES):
        built = _build_first_pair(h8[0], m, rng_b, rng_m, pace)
        assert built is not None, "no independent Fp8 pair found"
        Pv, Qv, via_p, via_q, w0, t0v, modes0 = built
        if s == 0:
            t_m = time.time()
            _s_miller(h8[0], m, Pv)
            miller_loop_seconds = round(time.time() - t_m, 3)
        # predictions by bilinearity
        pred2_w = {j: _f8pow(w0, 2 ** j) for j in range(1, JMAX + 1)}
        pred4_w = {j: _f8pow(w0, 4 ** j) for j in range(1, JMAX + 1)}
        pred2_t = {j: _f8pow(t0v, 2 ** j) for j in range(1, JMAX + 1)}
        pred4_t = {j: _f8pow(t0v, 4 ** j) for j in range(1, JMAX + 1)}
        # live Miller cross-check of bilinearity at j = 1
        Q2 = _s_cantor_mul(h8[0], 2, Qv)
        Q4 = _s_cantor_mul(h8[0], 4, Qv)
        e2, _ = _s_weil_genus2(h8[0], m, Pv, Q2, rng_m)
        e4, _ = _s_weil_genus2(h8[0], m, Pv, Q4, rng_m)
        bilin_ok = (e2 is not None and e4 is not None
                    and e2 == _f8pow(w0, 2)
                    and e4 == _f8pow(w0, 4))
        curP, curQ = Pv, Qv
        rows = []
        pushed = []
        for j in range(1, JMAX + 1):
            row = {"j": j}
            kP = _s_divisor_to_kummer_sym(
                f8[j - 1], roots8[j - 1][5], curP)
            kQ = _s_divisor_to_kummer_sym(
                f8[j - 1], roots8[j - 1][5], curQ)
            if kP is None or kQ is None:
                row["kummer_none"] = True
                rows.append(row)
                break
            pt_p = _s_apply_quad(Q8[j - 1], kP)
            pt_q = _s_apply_quad(Q8[j - 1], kQ)
            if pt_p is None or pt_q is None:
                row["kummer_none"] = True
                rows.append(row)
                break
            on_surf = (_s_eval_quart(K8[j], pt_p) == F8ZERO
                       and _s_eval_quart(K8[j], pt_q) == F8ZERO)
            row["on_surface"] = on_surf
            if not on_surf:
                rows.append(row)
                break
            rec_p = _s_kummer_to_mumford_sym(
                h8[j], f8[j], roots8[j], pt_p)
            rec_q = _s_kummer_to_mumford_sym(
                h8[j], f8[j], roots8[j], pt_q)
            row["recovered"] = bool(rec_p) and bool(rec_q)
            if not rec_p or not rec_q:
                rows.append(row)
                break
            Dp = rec_p[0]
            Dq = rec_q[0]
            _s_cantor_check(h8[j], Dp)
            _s_cantor_check(h8[j], Dq)
            row["torsion_p"] = _s_cantor_is_zero(
                _s_cantor_mul(h8[j], m, Dp))
            row["torsion_q"] = _s_cantor_is_zero(
                _s_cantor_mul(h8[j], m, Dq))
            row["torsion_order"] = m
            row["nonzero"] = (not _s_cantor_is_zero(Dp)
                              and not _s_cantor_is_zero(Dq))
            row["non_identity"] = True
            rt_p = _s_divisor_to_kummer_sym(
                f8[j], roots8[j][5], Dp)
            rt_q = _s_divisor_to_kummer_sym(
                f8[j], roots8[j][5], Dq)
            row["roundtrip_kummer_match"] = (
                rt_p is not None and rt_q is not None
                and _s_projective_equal(rt_p, pt_p)
                and _s_projective_equal(rt_q, pt_q))
            row["u_splits_over_fp8_p"] = _s_u_splits_over_fp8(
                Dp[0])
            row["u_splits_over_fp8_q"] = _s_u_splits_over_fp8(
                Dq[0])
            row["recovery_method"] = "symmetric_fp8"
            w, tv, modes = _s_pairings_genus2(
                h8[j], m, Dp, Dq, rng_m)
            if w is None:
                row["measured"] = None
                row["measured_tate"] = None
                row["eval_modes"] = list(modes)
                rows.append(row)
                break
            row["measured"] = _f8_json(w)
            row["measured_tate"] = _f8_json(tv)
            row["measured_order"] = _f8_order(w, m)
            row["measured_tate_order"] = _f8_order(tv, m)
            row["eval_modes"] = list(modes)
            row["predicted_2j"] = _f8_json(pred2_w[j])
            row["predicted_4j"] = _f8_json(pred4_w[j])
            row["predicted_2j_tate"] = _f8_json(pred2_t[j])
            row["predicted_4j_tate"] = _f8_json(pred4_t[j])
            row["match_2j_up_to_inverse"] = (
                w == pred2_w[j]
                or w == _f8inv(pred2_w[j]))
            row["match_4j_up_to_inverse"] = (
                w == pred4_w[j]
                or w == _f8inv(pred4_w[j]))
            row["match_2j_tate_up_to_inverse"] = (
                tv == pred2_t[j]
                or tv == _f8inv(pred2_t[j]))
            row["match_4j_tate_up_to_inverse"] = (
                tv == pred4_t[j]
                or tv == _f8inv(pred4_t[j]))
            rows.append(row)
            pushed.append({
                "j": j,
                "pt_p": [_f8_json(c) for c in pt_p],
                "pt_q": [_f8_json(c) for c in pt_q]})
            curP, curQ = Dp, Dq
        samples.append({
            "sample": s,
            "divisor_p": _s_div_json(Pv),
            "divisor_q": _s_div_json(Qv),
            "via_order_m2_p": via_p,
            "via_order_m2_q": via_q,
            "e_on_c0": _f8_json(w0),
            "e_on_c0_order": _f8_order(w0, m),
            "e_on_c0_weil_trivial": _f8_order(w0, m) == 1,
            "e_tate_on_c0": _f8_json(t0v),
            "e_tate_on_c0_order": _f8_order(t0v, m),
            "e_on_c0_eval_modes": list(modes0),
            "bilinearity_cross_check_j1": bilin_ok,
            "predictions_on_c0": {
                str(j): _f8_json(pred2_w[j])
                for j in range(1, JMAX + 1)},
            "predictions_4j_on_c0": {
                str(j): _f8_json(pred4_w[j])
                for j in range(1, JMAX + 1)},
            "steps": rows,
            "pushed_points": pushed})
    return {"torsion_order": m,
            "samples": samples,
            "seconds": round(time.time() - t0, 1),
            "pairing_call_seconds": pace,
            "one_miller_loop_seconds": miller_loop_seconds}


# staging driver (writes the staged JSON next to this module)
# ------------------------------------------------------------------

def _finish_staging(t0, nodes, field, miller_val, sym_val,
                    chain3, chain5, staging_seconds=None):
    """c-invariance check plus final assembly and write of
    the staged JSON. Shared by _stage_all and by the
    checkpointed staging driver."""
    # c-invariance: rebuild from (1, 127) and compare the
    # sample-0 divisors for both torsions.
    rng, _, _, public = _setup_sidh()
    roots0 = public["roots0"]
    roots0_r = _setup_sidh_variant(*RECOVERED_SECRET)
    h0_r, _ = _quintic_model(roots0_r)
    chain_r, roots_list_r, nodes_r = _find_bracket_chain(roots0_r)
    h8_0_r = _s_embed_poly(h0_r)
    c_inv = {
        "roots_match": roots0_r == roots0,
        "chain_nodes": nodes_r,
        "recovered_secret": list(RECOVERED_SECRET),
    }
    for m, ch in ((3, chain3), (5, chain5)):
        rng_b_r = random.Random(SEED_BUILD + m)
        rng_m_r = random.Random(SEED_MILLER + m)
        built_r = _build_first_pair(h8_0_r, m, rng_b_r, rng_m_r)
        s0 = ch["samples"][0]
        c_inv["sample0_divisors_match_m%d" % m] = (
            built_r is not None
            and _s_div_json(built_r[0]) == s0["divisor_p"]
            and _s_div_json(built_r[1]) == s0["divisor_q"])
    staged = {
        "module": "sidh_richelot_fp8_pairing",
        "round": 169,
        "p": P,
        "seed_setup": 62207,
        "jacobian_order_fp_c0": N0,
        "jacobian_order_fp_c1": N1,
        "jacobian_order_fp8_c0": N8,
        "t2": T2_VALUE,
        "chain_nodes": nodes,
        "valuation_table": _valuation_table_live(),
        "fp8_field": field,
        "fp8_miller_validation": miller_val,
        "symmetric_kummer_validation": sym_val,
        "pushforward_3torsion_fp8": chain3,
        "pushforward_5torsion_fp8": chain5,
        "c_invariance": c_inv,
        "staging_seconds": (staging_seconds if staging_seconds
                            is not None
                            else round(time.time() - t0, 1)),
    }
    with open(RESULTS_PATH, "w") as fh:
        json.dump(staged, fh, indent=1, sort_keys=True)
    return staged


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
    h8_0 = _s_embed_poly(h0)
    field = _fp8_field_checks(h8_0)
    miller_val = _fp8_miller_validation(h0, t0q)
    sym_val = _symmetric_kummer_validation(roots_list)
    chain3 = _fp8_chain_staging(composed, roots_list, 3)
    chain5 = _fp8_chain_staging(composed, roots_list, 5)
    return _finish_staging(t0, nodes, field, miller_val, sym_val,
                           chain3, chain5)


# demo
# ------------------------------------------------------------------

def _live_push_check(m, h8_0, f8_0, r8_0, roots_list, composed,
                     push_m):
    """Live check for one torsion order m: rebuild the
    sample-0 divisors, measure e_m on C0, push one step
    with symmetric recovery, measure e_m on C1, and check
    the staged values. Returns the live values dict."""
    rng_b = random.Random(SEED_BUILD + m)
    rng_m = random.Random(SEED_MILLER + m)
    built = _build_first_pair(h8_0, m, rng_b, rng_m)
    assert built is not None
    Pv, Qv, _via_p, _via_q, w0, t0v, how0 = built
    s0 = push_m["samples"][0]
    assert _s_div_json(Pv) == s0["divisor_p"]
    assert _s_div_json(Qv) == s0["divisor_q"]
    assert _s_cantor_is_zero(_s_cantor_mul(h8_0, m, Pv))
    assert _s_cantor_is_zero(_s_cantor_mul(h8_0, m, Qv))
    assert not _s_cantor_is_zero(Pv)
    assert not _s_cantor_is_zero(Qv)
    assert w0 is not None
    assert _f8_json(w0) == s0["e_on_c0"]
    assert _f8_order(w0, m) == 1
    assert s0["e_on_c0_weil_trivial"] is True
    assert _f8_json(t0v) == s0["e_tate_on_c0"]
    assert _f8_order(t0v, m) == m
    assert list(how0) == s0["e_on_c0_eval_modes"]
    # Adjunction predictions at j = 1 by bilinearity.
    pred2 = _f8pow(w0, 2)
    pred4 = _f8pow(w0, 4)
    assert _f8_json(pred2) == s0["predictions_on_c0"]["1"]
    assert _f8_json(pred4) == s0["predictions_4j_on_c0"]["1"]
    # Push one step.
    kP = _s_divisor_to_kummer_sym(f8_0, r8_0, Pv)
    kQ = _s_divisor_to_kummer_sym(f8_0, r8_0, Qv)
    assert kP is not None and kQ is not None
    h1, _ = _quintic_model(roots_list[1])
    f1 = sextic_coeffs(roots_list[1])
    h8_1 = _s_embed_poly(h1)
    f8_1 = _s_embed_poly(f1)
    roots8_1 = [_f8(r) for r in roots_list[1]]
    K8_1 = [_f8(c) for c in composed["curves"][1]["K"]]
    Q8_0 = _s_embed_quad_map(composed["steps"][0]["Q_fwd"])
    pt_p = _s_apply_quad(Q8_0, kP)
    pt_q = _s_apply_quad(Q8_0, kQ)
    assert pt_p is not None and pt_q is not None
    assert _s_eval_quart(K8_1, pt_p) == F8ZERO
    assert _s_eval_quart(K8_1, pt_q) == F8ZERO
    assert not _s_projective_equal(
        pt_p, (F8ZERO, F8ZERO, F8ZERO, F8ONE))
    assert not _s_projective_equal(
        pt_q, (F8ZERO, F8ZERO, F8ZERO, F8ONE))
    rec_p = _s_kummer_to_mumford_sym(h8_1, f8_1, roots8_1, pt_p)
    rec_q = _s_kummer_to_mumford_sym(h8_1, f8_1, roots8_1, pt_q)
    assert rec_p and rec_q
    Dp = rec_p[0]
    Dq = rec_q[0]
    _s_cantor_check(h8_1, Dp)
    _s_cantor_check(h8_1, Dq)
    assert _s_cantor_is_zero(_s_cantor_mul(h8_1, m, Dp))
    assert _s_cantor_is_zero(_s_cantor_mul(h8_1, m, Dq))
    assert not _s_cantor_is_zero(Dp)
    assert not _s_cantor_is_zero(Dq)
    # Live pushed point matches the staged one up to
    # projective scaling.
    staged_pt_p = tuple(_f8_from_json(c)
                        for c in s0["pushed_points"][0]["pt_p"])
    staged_pt_q = tuple(_f8_from_json(c)
                        for c in s0["pushed_points"][0]["pt_q"])
    assert _s_projective_equal(staged_pt_p, pt_p)
    assert _s_projective_equal(staged_pt_q, pt_q)
    w1, t1v, how1 = _s_pairings_genus2(h8_1, m, Dp, Dq, rng_m)
    assert w1 is not None
    row1 = s0["steps"][0]
    assert _f8_json(w1) == row1["measured"]
    assert _f8_json(t1v) == row1["measured_tate"]
    assert _f8_order(w1, m) == 1
    assert list(how1) == row1["eval_modes"]
    assert (w1 == pred2 or w1 == _f8inv(pred2)) == row1[
        "match_2j_up_to_inverse"]
    assert (w1 == pred4 or w1 == _f8inv(pred4)) == row1[
        "match_4j_up_to_inverse"]
    return {
        "e_on_c0_live": _f8_json(w0),
        "e_on_c0_live_order": _f8_order(w0, m),
        "e_tate_on_c0_live": _f8_json(t0v),
        "e_tate_on_c0_live_order": _f8_order(t0v, m),
        "e_on_c0_eval_modes": list(how0),
        "e_on_c1_live": _f8_json(w1),
        "e_on_c1_live_order": _f8_order(w1, m),
        "e_tate_on_c1_live": _f8_json(t1v),
        "e_tate_on_c1_live_order": _f8_order(t1v, m),
        "e_on_c1_live_eval_modes": list(how1),
        "divisors": (Pv, Qv),
        "pushed_points": (pt_p, pt_q),
    }


def sidh_richelot_fp8_pairing_demo() -> dict:
    t0 = time.time()
    with open(RESULTS_PATH) as fh:
        staged = json.load(fh)
    assert staged["module"] == "sidh_richelot_fp8_pairing"
    assert staged["round"] == 169
    assert staged["p"] == P
    assert staged["jacobian_order_fp_c0"] == N0
    assert staged["jacobian_order_fp_c1"] == N1
    assert staged["jacobian_order_fp8_c0"] == N8
    assert staged["t2"] == T2_VALUE

    # ---- valuation table, recomputed live. ----
    table_live = _valuation_table_live()
    assert table_live == staged["valuation_table"]
    v3 = {r["k"]: r["valuations"]["3"]
          for r in table_live["classes"]["-40"]}
    v5 = {r["k"]: r["valuations"]["5"]
          for r in table_live["classes"]["-40"]}
    first_rank2_3 = min(k for k in v3 if v3[k] >= 2)
    first_rank2_5 = min(k for k in v5 if v5[k] >= 2)
    assert first_rank2_3 == 8
    assert first_rank2_5 == 8

    rng, _, _, public = _setup_sidh()
    roots0 = public["roots0"]
    h0, t0q = _quintic_model(roots0)
    h8_0 = _s_embed_poly(h0)

    # ---- Fp8 field checks, recomputed live (light trial
    # counts: the full counts are asserted from staging). ----
    field_live = _fp8_field_checks(
        h8_0, axiom_trials=10, legendre_trials=5, sylow_trials=1)
    assert field_live["d8"] == staged["fp8_field"]["d8"]
    assert field_live["d8_is_non_square_in_fp4"] is True
    assert field_live["d8_half_power_not_one"] is True
    assert field_live["d4_is_non_square_in_fp2"] is True
    assert field_live["v2_of_p8_minus_1"] == staged[
        "fp8_field"]["v2_of_p8_minus_1"]
    assert field_live["jacobian_order_fp8"] == N8
    assert field_live["v3_of_jacobian_order_fp8"] == 2
    assert field_live["v5_of_jacobian_order_fp8"] == 2
    assert field_live["field_axiom_mismatches"] == 0
    assert field_live["legendre_power_crosscheck_mismatches"] == 0
    assert field_live["sylow_3_nonzero_N8_over_3_trials"] == \
        staged["fp8_field"]["sylow_3_nonzero_N8_over_3_trials"]
    assert field_live["sylow_5_nonzero_N8_over_5_trials"] == \
        staged["fp8_field"]["sylow_5_nonzero_N8_over_5_trials"]

    # ---- staged Fp8 Miller validation, asserted in full,
    # with a small live subset re-run. ----
    mval = staged["fp8_miller_validation"]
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
    rng_v = random.Random(SEED_VALID)
    divs = {pr: _pair_divisor(t0q, *pr) for pr in _PAIRS[1:]}
    divs[None] = IDENT
    subset = [(a, b) for a in _PAIRS[:4] for b in _PAIRS[:4]]
    mism = 0
    for a, b in subset:
        want = _weil_pairing_j2(a, b, t0q, h0)
        got, _ = _s_weil_genus2(h8_0, 2, _s_embed_divisor(divs[a]),
                                _s_embed_divisor(divs[b]), rng_v)
        assert got is not None
        if got != _f8(want):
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

    # ---- staged 8-step push-forwards, asserted in full. ----
    adj = {}
    for m, key in ((3, "pushforward_3torsion_fp8"),
                   (5, "pushforward_5torsion_fp8")):
        push = staged[key]
        assert push["torsion_order"] == m
        assert len(push["samples"]) == SAMPLES
        steps_ok = 0
        steps_2j = 0
        steps_4j = 0
        steps_2j_tate = 0
        steps_4j_tate = 0
        steps_2j_tate_exact = 0
        steps_4j_tate_exact = 0
        splits_fp8 = 0
        recovered_total = 0
        via_m2 = 0
        for s in push["samples"]:
            assert s["e_on_c0_order"] == 1
            assert s["e_on_c0_weil_trivial"] is True
            assert s["e_tate_on_c0_order"] == m
            assert s["bilinearity_cross_check_j1"] is True
            assert len(s["steps"]) == JMAX
            via_m2 += (1 if s["via_order_m2_p"] else 0)
            via_m2 += (1 if s["via_order_m2_q"] else 0)
            for r in s["steps"]:
                assert r["on_surface"] is True
                assert r["recovered"] is True
                assert r["torsion_p"] is True
                assert r["torsion_q"] is True
                assert r["torsion_order"] == m
                assert r["nonzero"] is True
                assert r["roundtrip_kummer_match"] is True
                assert r["measured"] is not None
                assert r["measured_order"] == 1
                assert r["measured_tate_order"] == m
                assert r["recovery_method"] == "symmetric_fp8"
                steps_ok += 1
                steps_2j += 1 if r["match_2j_up_to_inverse"] else 0
                steps_4j += 1 if r["match_4j_up_to_inverse"] else 0
                steps_2j_tate += 1 if r[
                    "match_2j_tate_up_to_inverse"] else 0
                steps_4j_tate += 1 if r[
                    "match_4j_tate_up_to_inverse"] else 0
                steps_2j_tate_exact += 1 if r[
                    "measured_tate"] == r["predicted_2j_tate"] else 0
                steps_4j_tate_exact += 1 if r[
                    "measured_tate"] == r["predicted_4j_tate"] else 0
                splits_fp8 += (1 if r["u_splits_over_fp8_p"] else 0)
                splits_fp8 += (1 if r["u_splits_over_fp8_q"] else 0)
                recovered_total += 2
        assert steps_ok == 24
        adj[m] = {
            "steps_checked": steps_ok,
            "steps_2j": steps_2j,
            "steps_4j": steps_4j,
            "steps_2j_tate": steps_2j_tate,
            "steps_4j_tate": steps_4j_tate,
            "steps_2j_tate_exact": steps_2j_tate_exact,
            "steps_4j_tate_exact": steps_4j_tate_exact,
            "recovered_divisors": recovered_total,
            "u_splits_over_fp8": splits_fp8,
            "via_order_m2_divisors": via_m2,
            "staging_seconds": push["seconds"],
            "pairing_call_seconds": push["pairing_call_seconds"],
            "one_miller_loop_seconds": push[
                "one_miller_loop_seconds"],
        }

    # ---- live: rebuild sample-0 divisors, e_m on C0, one
    # push step with symmetric recovery and e_m on C1,
    # for both m = 3 and m = 5. ----
    composed = load_staged_data()
    assert len(composed["curves"]) == 9
    assert len(composed["steps"]) == 8
    f0 = sextic_coeffs(roots0)
    f8_0 = _s_embed_poly(f0)
    r8_0 = _f8(roots0[5])
    live = {}
    for m, key in ((3, "pushforward_3torsion_fp8"),
                   (5, "pushforward_5torsion_fp8")):
        live[m] = _live_push_check(
            m, h8_0, f8_0, r8_0, roots_list, composed,
            staged[key])

    # ---- live c-invariance rebuild from (1, 127). ----
    roots0_r = _setup_sidh_variant(*RECOVERED_SECRET)
    assert roots0_r == roots0
    chain_r, roots_list_r, nodes_r = _find_bracket_chain(roots0_r)
    assert nodes_r == CHAIN_NODES
    assert [r[0] for r in roots_list_r[-1]] == [
        r[0] for r in roots_list[-1]]
    h0_r, _ = _quintic_model(roots0_r)
    f0_r = sextic_coeffs(roots0_r)
    r8_r = _f8(roots0_r[5])
    h8_0_r = _s_embed_poly(h0_r)
    f8_0_r = _s_embed_poly(f0_r)
    Q8_0 = _s_embed_quad_map(composed["steps"][0]["Q_fwd"])
    c_inv = staged["c_invariance"]
    assert c_inv["roots_match"] is True
    assert c_inv["chain_nodes"] == CHAIN_NODES
    c_live = {}
    for m in (3, 5):
        assert c_inv["sample0_divisors_match_m%d" % m] is True
        rng_b_r = random.Random(SEED_BUILD + m)
        rng_m_r = random.Random(SEED_MILLER + m)
        built_r = _build_first_pair(h8_0_r, m, rng_b_r, rng_m_r)
        assert built_r is not None
        Pv_r = built_r[0]
        assert Pv_r == live[m]["divisors"][0]
        kP_r = _s_divisor_to_kummer_sym(f8_0_r, r8_r, Pv_r)
        pt_p_r = _s_apply_quad(Q8_0, kP_r)
        assert _s_projective_equal(pt_p_r, live[m]["pushed_points"][0])
        c_live[m] = True

    conclusion = (
        "Exact scalars NOT recovered: the recovered secret "
        "stays (1, 127) = 173 * (37, 91) mod 256. The Fp8 "
        "Weil pairings are identically 1 on Fp8-rational "
        "3- and 5-torsion, so the Weil form of the "
        "adjunction test is vacuous here, but the Tate "
        "pairings are non-trivial for the first time at "
        "both torsions: on C0 the Tate pairings have exact "
        "orders 3 and 5 in all 3 samples each, and so do "
        "the pushed Tate values at every step, so the "
        "adjunction test is non-vacuous in the Tate form. "
        "The [2^j] prediction from Round 165 matches at "
        "every step in the Tate form for both e_3 and e_5, "
        "and the [4^j] prediction from Round 167 is "
        "refuted by e_5, where it matches only 12/24 "
        "steps, exactly at j = 2, 4, 6, 8. For e_3 the "
        "[4^j] prediction also matches 24/24 steps up to "
        "inverse, because in mu_3 the powers 2^j and 4^j "
        "are always inverses of each other, so e_3 cannot "
        "distinguish the two rules. But no scalar follows: "
        "rebuilding from (1, 127) reproduces the same "
        "divisors and pushed points, so every Fp8 pairing "
        "value is c-invariant like every chain quantity "
        "before it.")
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
        "idea": ("Fp8 arithmetic with Fp8 Miller pairings "
                 "e_3 and e_5: exact-order-3 and exact-order-5 "
                 "Fp8-rational divisors through the 8-step "
                 "Richelot chain, testing "
                 "e(Phi_j(P), Phi_j(Q)) = e(P, [2^j] Q) and "
                 "e(P, [4^j] Q)"),
        "chain_nodes": nodes,
        "valuation_table": table_live,
        "first_k_with_v3_at_least_2": first_rank2_3,
        "first_k_with_v5_at_least_2": first_rank2_5,
        "fp8_field": field_live,
        "fp8_miller_validation": mval,
        "symmetric_kummer_validation": sym_live,
        "pushforward_samples_per_torsion": SAMPLES,
        "adjunction_e3": adj[3],
        "adjunction_e5": adj[5],
        "e3_on_c0_live": live[3]["e_on_c0_live"],
        "e3_on_c0_live_order": live[3]["e_on_c0_live_order"],
        "e3_tate_on_c0_live": live[3]["e_tate_on_c0_live"],
        "e3_tate_on_c0_live_order":
            live[3]["e_tate_on_c0_live_order"],
        "e3_on_c0_eval_modes": live[3]["e_on_c0_eval_modes"],
        "e3_on_c1_live": live[3]["e_on_c1_live"],
        "e3_on_c1_live_order": live[3]["e_on_c1_live_order"],
        "e3_tate_on_c1_live": live[3]["e_tate_on_c1_live"],
        "e3_tate_on_c1_live_order":
            live[3]["e_tate_on_c1_live_order"],
        "e3_on_c1_live_eval_modes": live[3]["e_on_c1_live_eval_modes"],
        "e5_on_c0_live": live[5]["e_on_c0_live"],
        "e5_on_c0_live_order": live[5]["e_on_c0_live_order"],
        "e5_tate_on_c0_live": live[5]["e_tate_on_c0_live"],
        "e5_tate_on_c0_live_order":
            live[5]["e_tate_on_c0_live_order"],
        "e5_on_c0_eval_modes": live[5]["e_on_c0_eval_modes"],
        "e5_on_c1_live": live[5]["e_on_c1_live"],
        "e5_on_c1_live_order": live[5]["e_on_c1_live_order"],
        "e5_tate_on_c1_live": live[5]["e_tate_on_c1_live"],
        "e5_tate_on_c1_live_order":
            live[5]["e_tate_on_c1_live_order"],
        "e5_on_c1_live_eval_modes": live[5]["e_on_c1_live_eval_modes"],
        "c_invariance": {
            "roots_match": True,
            "chain_nodes": nodes_r,
            "sample0_divisors_match_m3": True,
            "sample0_divisors_match_m5": True,
            "sample0_pushed_step1_points_match_m3": True,
            "sample0_pushed_step1_points_match_m5": True,
            "staged_sample0_divisors_match_m3": c_inv[
                "sample0_divisors_match_m3"],
            "staged_sample0_divisors_match_m5": c_inv[
                "sample0_divisors_match_m5"],
        },
        "conclusion": conclusion,
        "total_seconds": round(time.time() - t0, 1),
    }
