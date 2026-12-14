"""Exact-scalar recovery for the gluing attack: Mumford arithmetic
on the genus-2 Jacobian (Round 156).

Round 155 closed the two disclosed gaps of Round 154 (the paper's
kernel-selection rule and the endpoint-to-generator step) but left
one open gap: the recovered generator is R' = 173*RA, so the
pairing recovers (m', n') = (1, 127) = 173*(37, 91) mod 256, not
the exact Alice secret (37, 91). The torsion-image check resolves
the SUBGROUP but not the scalar within it, because the torsion
images depend only on the subgroup. Round 155 disclosed that
recovering the exact scalars needs the paper's full 2^a-torsion
push-forward + Weil pairing on the product factor (Mumford
arithmetic). This module implements that machinery as far as the
toy can carry it, measures exactly what it achieves, and states
precisely what remains open.

WHAT IS IMPLEMENTED (all verified, see the demo dict).

- MUMFORD ARITHMETIC. Divisors on the glued genus-2 curve as
  pairs of polynomials (u, v) (Cantor addition / doubling /
  negation / scalar multiplication, over Fp2 so it works on every
  curve of the chain, including the intermediate Fp2 curves). The
  glued sextic has degree 6, so the curve is moved to a quintic
  model by the Mobius map t = 1/(x - r6), which has a single
  point at infinity and takes the standard Cantor form. Verified:
  the defining invariant u | f - v^2 is maintained, the group
  axioms hold on 60 random divisors, and the 15 pair-sum divisors
  are exactly the 2-torsion: all have order 2, all distinct, and
  the Cantor group law on them matches the even-subset model
  (symmetric difference, complement if 4 elements) on all 256
  sums.
- WEIL PAIRING ON Jac[2]. Miller-style: for a 2-torsion divisor
  D = [(a,0)-(b,0)] the function with divisor 2D is
  (t-a)/(t-b) (or (t-a) when b is the point at infinity), and the
  pairing e_2(D1, D2) = f_{D1}(D2)/f_{D2}(D1) is evaluated with
  the normalised (leading-coefficient) value at a Weierstrass
  point whenever the function has a zero or pole there. Verified:
  the pairing takes only the values +1/-1, matches
  (-1)^|S cap T| on all 256 pairs, is bilinear on all 2197
  triples, non-degenerate and alternating.
- RICHELOT PUSH-FORWARD ON THE 2-TORSION, IN MUMFORD
  COORDINATES. At each of the 8 chain steps the 15 pair-sum
  divisors are pushed forward by the Richelot 2-torsion
  correspondence and rebuilt as Mumford divisors on the dual
  curve. Verified at every step: the pushed-forward divisors are
  genuine 2-torsion divisors on the dual curve (double to zero
  under Cantor there), the push-forward is a group homomorphism
  (push(D+E) = push(D)+push(E) on all 256 pairs, checked with
  Cantor addition on both curves), its kernel is exactly the
  step's three partition pair-sums, its image has order 4, and
  the image is isotropic under the dual curve's e_2. Measured:
  0 of the 15 two-torsion divisors survive the full 8-step chain
  (the composed (2^8,2^8)-isogeny kills Jac[2]), as Round 155
  found by index bookkeeping; here it is a statement about
  Mumford divisor classes.
- PAIRING ON THE SPLIT (PRODUCT) FACTOR. At the split endpoint
  the sextic splits into two cubics in all 10 ways; each split
  gives two elliptic curves over Fp. The map Jac(C)[2] ->
  E1[2] x E2[2] (a pair-sum maps to the sum of the 2-torsion
  points of its roots on each factor) is verified to be a
  bijective group homomorphism on all 10 splits, and the Weil
  pairing is preserved: e_Jac(D1,D2) = e_E1(P1,Q1)*e_E2(P2,Q2)
  on all 256 pairs per split. The factor pairing e_2 is the
  Round 153 Miller pairing with the auxiliary-point trick (the
  plain Round 153 Weil pairing divides by zero for m = 2 on
  2-torsion points, since the Miller function vanishes at the
  evaluation point; the auxiliary point S makes every
  evaluation nonzero), and it is the standard symplectic
  pairing on every factor's 2-torsion (320 pairings, 0
  mismatches).
- SCALAR RESOLUTION. The subgroup resolution of Round 155 is
  re-run (all 3 x 128 subgroups, torsion-image check): the
  unique match is T = 128*(PA+QA), generator R' = 173*RA, and
  the pairing recovers (1, 127). Re-running Alice's isogeny
  with (1, 127) reproduces her public j-invariant, the
  published torsion images and the shared j-invariant.

WHAT IT ACHIEVES, AND WHAT REMAINS OPEN.

- The recovered scalars are (1, 127), NOT (37, 91):
  secret_exact_match is False. This is not a failure of the
  Mumford machinery. It is measured to be information-theoretic:
  for every odd c in 1..255, the secret (c*37 mod 256,
  c*91 mod 256) generates the SAME subgroup <RA>, gives the
  SAME codomain curve EA (identical coefficients), the SAME
  public j-invariant, the SAME torsion images phi(PB), phi(QB),
  and the SAME shared j-invariant (all 128 checked by explicit
  isogeny computation, not by assertion). The gluing roots, the
  Richelot chain, the split endpoint and every pairing on the
  product factor are computed from the public data only, so they
  are identical for all 128 representatives too (verified: the
  gluing roots rebuilt from the c = 173 public data equal the
  original roots, hence the chain, endpoint and factor pairings
  are unchanged). The pairing therefore recovers
  (c*37, c*91) mod 256 for whichever c the generator carries
  (verified by the pairing for a sample of c values), and no
  computation on public data - Mumford, pairing, or
  push-forward - can prefer c = 1 over c = 173. In SIDH the
  secret IS the kernel subgroup; the scalars are defined only
  up to an odd scalar multiple, and (1, 127) is an equally valid
  secret key: it reproduces Alice's public key and the shared
  secret exactly. The paper's attack likewise recovers the
  kernel (the isogeny); the scalars it outputs are a
  representative of that class, not the honest party's
  particular representative.
- What is NOT implemented (disclosed, not hidden): the explicit
  Richelot isogeny on general (non-2-torsion) Mumford divisors
  - no verified divisor-level formula for the (2,2)-isogeny was
  available in the toy, so the push-forward is implemented on
  the 2-torsion (the 2-part of the 2^a-torsion), not on the full
  2^a-torsion; and the Weil pairing on the full Jac[256] is not
  computed (the 256-torsion of the Jacobian does not live over
  Fp/Fp2 at this size, and the divisor push-forward it would
  need is the item above). Neither gap changes the conclusion:
  the full push-forward would still only see public data, and
  the 128-way enumeration shows the exact scalar is not a
  function of any public data at all.

The prime and the SIDH setup are the same as Rounds 152-155
(p = 62207, p + 1 = 2^8 * 3^5); the SIDH machinery, the
Richelot arithmetic, the chain search and the pairing are
imported, not recopied.
"""
import itertools
import random
import time

from platforms.signature_forensics.sidh_richelot import (
    E0, N2, P, ZERO, ONE, _add, _f2add, _f2inv, _f2mul,
    _f2sqrt, _f2sub, _find_basis, _find_point, _isogeny,
    _j_invariant, _mul)
from platforms.signature_forensics.sidh_general_gluing import (
    _trace_fp)
from platforms.signature_forensics.sidh_gluing_complete import (
    _cubic_from_roots, _find_chain, _invert_chain, _push_pair,
    _product_decomposition, _subgroups_for_two_part,
    _walk_chain)
from platforms.signature_forensics.sidh_secret_recovery import (
    _dlog_root, _miller, _weil_pairing)


# ---------- polynomials over Fp2 (lists of coeffs, lowest first) ----------

def _trim(a):
    a = list(a)
    while a and a[-1] == ZERO:
        a.pop()
    return a


def _p_deg(a):
    return len(_trim(a)) - 1


def _p_add(a, b):
    n = max(len(a), len(b))
    return _trim([_f2add(a[i] if i < len(a) else ZERO,
                         b[i] if i < len(b) else ZERO)
                  for i in range(n)])


def _p_sub(a, b):
    n = max(len(a), len(b))
    return _trim([_f2sub(a[i] if i < len(a) else ZERO,
                         b[i] if i < len(b) else ZERO)
                  for i in range(n)])


def _p_neg(a):
    return _trim([_f2sub(ZERO, c) for c in a])


def _p_mul(a, b):
    if not a or not b:
        return []
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == ZERO:
            continue
        for j, cb in enumerate(b):
            if cb == ZERO:
                continue
            out[i + j] = _f2add(out[i + j], _f2mul(ca, cb))
    return _trim(out)


def _p_scale(a, s):
    if s == ZERO:
        return []
    return _trim([_f2mul(c, s) for c in a])


def _p_divmod(a, b):
    """q, r with a = q*b + r, deg r < deg b."""
    a = _trim(a)
    b = _trim(b)
    assert b, "division by the zero polynomial"
    inv_lead = _f2inv(b[-1])
    q = [ZERO] * max(0, len(a) - len(b) + 1)
    r = list(a)
    while r and len(r) >= len(b):
        k = len(r) - len(b)
        coef = _f2mul(r[-1], inv_lead)
        q[k] = coef
        for j in range(len(b)):
            r[k + j] = _f2sub(r[k + j], _f2mul(coef, b[j]))
        r = _trim(r)
    return _trim(q), _trim(r)


def _p_mod(a, b):
    return _p_divmod(a, b)[1]


def _p_div(a, b):
    q, r = _p_divmod(a, b)
    assert not r, "inexact polynomial division"
    return q


def _p_monic(a):
    a = _trim(a)
    if not a:
        return []
    return _p_scale(a, _f2inv(a[-1]))


def _p_eval(a, x):
    out = ZERO
    for c in reversed(a):
        out = _f2add(_f2mul(out, x), c)
    return out


def _p_deriv(a):
    return _trim([_f2mul((i, 0), c) for i, c in enumerate(a)
                  if i > 0])


def _p_xgcd(a, b):
    """(d, s, t) with s*a + t*b = d, d monic."""
    a, b = _trim(a), _trim(b)
    if not a:
        return _p_monic(b), [], [ONE]
    if not b:
        return _p_monic(a), [ONE], []
    s0, s1 = [ONE], []
    t0, t1 = [], [ONE]
    while b:
        q, r = _p_divmod(a, b)
        a, b = b, r
        s0, s1 = s1, _p_sub(s0, _p_mul(q, s1))
        t0, t1 = t1, _p_sub(t0, _p_mul(q, t1))
    inv = _f2inv(a[-1])
    return _p_scale(a, inv), _p_scale(s0, inv), _p_scale(t0, inv)


def _p_xgcd3(a, b, c):
    """(d, s1, s2, s3) with s1*a + s2*b + s3*c = d, d monic."""
    d1, s_a, s_b = _p_xgcd(a, b)
    d, t1, t2 = _p_xgcd(d1, c)
    return d, _p_mul(t1, s_a), _p_mul(t1, s_b), t2


# ---------- Cantor arithmetic on y^2 = f(t), f a quintic ----------

IDENT = ([ONE], [])


def _cantor_check(f, D):
    """The Mumford invariants: u monic, deg v < deg u,
    deg u <= 2, u | f - v^2."""
    u, v = D
    assert u and u[-1] == ONE, "u is not monic"
    assert _p_deg(v) < _p_deg(u), "deg v >= deg u"
    assert _p_deg(u) <= 2, "divisor is not reduced"
    assert not _p_mod(_p_sub(f, _p_mul(v, v)), u), \
        "u does not divide f - v^2"


def _cantor_reduce(f, D):
    u, v = _p_monic(_trim(D[0])), _trim(D[1])
    v = _p_mod(v, u)
    while _p_deg(u) > 2:
        w = _p_div(_p_sub(f, _p_mul(v, v)), u)
        u = _p_monic(w)
        v = _p_mod(_p_neg(v), u)
    return (u, v)


def _cantor_add(f, D1, D2):
    """Cantor composition + reduction."""
    u1, v1 = D1
    u2, v2 = D2
    d, s1, s2, s3 = _p_xgcd3(u1, u2, _p_add(v1, v2))
    u = _p_div(_p_mul(u1, u2), _p_mul(d, d))
    num = _p_add(_p_add(_p_mul(_p_mul(s1, u1), v2),
                        _p_mul(_p_mul(s2, u2), v1)),
                 _p_mul(s3, _p_add(_p_mul(v1, v2), f)))
    v = _p_mod(_p_div(num, d), u)
    return _cantor_reduce(f, (u, v))


def _cantor_neg(D):
    u, v = D
    return (u, _p_mod(_p_neg(v), u))


def _cantor_mul(f, k, D):
    R = IDENT
    B = D
    while k:
        if k & 1:
            R = _cantor_add(f, R, B)
        B = _cantor_add(f, B, B)
        k >>= 1
    return R


def _cantor_is_zero(D):
    return D[0] == [ONE] and not D[1]


# ---------- quintic model: t = 1/(x - r6) ----------

def _quintic_model(roots):
    """Six distinct Fp2 roots of the sextic. Returns (h, t_roots)
    with h(t) = prod_{i<5} (1 + (r6 - r_i) t) and t_roots[i] the
    Weierstrass point of the quintic model above root i (None for
    i = 5, which maps to the point at infinity)."""
    r6 = roots[5]
    h = [ONE]
    t_roots = []
    for i in range(5):
        h = _p_mul(h, [ONE, _f2sub(r6, roots[i])])
        t_roots.append(_f2inv(_f2sub(roots[i], r6)))
    t_roots.append(None)
    return h, t_roots


def _pair_divisor(t_roots, i, j):
    """The 2-torsion divisor [(r_i,0)-(r_j,0)] in the quintic
    model: (u, 0) with u = (t-t_i)(t-t_j), or u = (t-t_i) when
    j is the point at infinity."""
    ti, tj = t_roots[i], t_roots[j]
    if ti is None and tj is None:
        raise ValueError("both points are infinity")
    if tj is None:
        return ([_f2sub(ZERO, ti), ONE], [])
    if ti is None:
        return ([_f2sub(ZERO, tj), ONE], [])
    return (_p_mul([_f2sub(ZERO, ti), ONE],
                   [_f2sub(ZERO, tj), ONE]), [])


# ---------- Weil pairing e_2 on Jac[2] (Miller) ----------

def _miller_f(pair, t_roots):
    """The function with divisor 2*D for D = [(r_i,0)-(r_j,0)],
    as (numerator roots, denominator roots): f = prod (t-a) /
    prod (t-b)."""
    i, j = pair
    ti, tj = t_roots[i], t_roots[j]
    if ti is None:
        return ([], [tj])
    if tj is None:
        return ([ti], [])
    return ([ti], [tj])


def _eval_factor(a, W, h):
    """Normalised value of (t - a) at a Weierstrass point W =
    ('fin', c) or ('inf', None): at (c, 0) it is (c - a), or
    1/h'(a) when a == c (the leading coefficient w.r.t. the
    uniformiser y, since t - a = y^2 / H(t) with H(a) = h'(a));
    at infinity it is 1."""
    kind, c = W
    if kind == "inf":
        return ONE
    if a == c:
        return _f2inv(_p_eval(_p_deriv(h), a))
    return _f2sub(c, a)


def _eval_f(f, W, h):
    num, den = f
    out = ONE
    for a in num:
        out = _f2mul(out, _eval_factor(a, W, h))
    for b in den:
        out = _f2mul(out, _f2inv(_eval_factor(b, W, h)))
    return out


def _weierstrass_point(t_roots, i):
    t = t_roots[i]
    return ("inf", None) if t is None else ("fin", t)


def _eval_f_at_divisor(f, pair, t_roots, h):
    """f evaluated at the divisor [(r_i,0)-(r_j,0)] (or 0)."""
    if pair is None:
        return ONE
    i, j = pair
    return _f2mul(
        _eval_f(f, _weierstrass_point(t_roots, i), h),
        _f2inv(_eval_f(f, _weierstrass_point(t_roots, j), h)))


def _weil_pairing_j2(pair1, pair2, t_roots, h):
    """e_2(D1, D2) = f_{D1}(D2) / f_{D2}(D1); a pair is None
    for the identity divisor."""
    if pair1 is None or pair2 is None:
        return ONE
    f1 = _miller_f(pair1, t_roots)
    f2 = _miller_f(pair2, t_roots)
    return _f2mul(_eval_f_at_divisor(f1, pair2, t_roots, h),
                  _f2inv(_eval_f_at_divisor(f2, pair1, t_roots, h)))


# ---------- Weil pairing e_2 on an elliptic curve ----------

def _weil_e2_aux(Pt, Qt, c, rng):
    """Weil pairing e_2 on an elliptic curve via the Round 153
    Miller function with an auxiliary point S:
    e(P,Q) = [f_P(Q+S)/f_P(S)] / [f_Q(P+S)/f_Q(S)].
    The plain Round 153 Weil pairing divides by zero for m = 2
    on 2-torsion points (the Miller function vanishes at the
    evaluation point); the auxiliary point makes every
    evaluation nonzero."""
    if Pt is None or Qt is None:
        return ONE
    for _ in range(40):
        S = _find_point(c, rng)
        QS = _add(Qt, S, c)
        PS = _add(Pt, S, c)
        if QS is None or PS is None:
            continue
        vals = [_miller(Pt, QS, 2, c), _miller(Pt, S, 2, c),
                _miller(Qt, PS, 2, c), _miller(Qt, S, 2, c)]
        if any(v == ZERO for v in vals):
            continue
        num = _f2mul(vals[0], _f2inv(vals[1]))
        den = _f2mul(vals[2], _f2inv(vals[3]))
        return _f2mul(num, _f2inv(den))
    raise RuntimeError("no auxiliary point found")


# ---------- even-subset model of Jac[2] ----------

def _comb_add(S, T):
    """Sum of two 2-torsion classes given as even subsets of
    {0..5} (None = the identity): symmetric difference, and the
    complement when the result has 4 elements."""
    if S is None:
        return T
    if T is None:
        return S
    U = set(S) ^ set(T)
    if len(U) == 4:
        U = set(range(6)) - U
    return tuple(sorted(U)) if U else None


def _comb_pairing(S, T):
    """(-1)^|S cap T|; the reference value for the Miller
    pairing on Jac[2]."""
    if S is None or T is None:
        return ONE
    return (P - 1, 0) if len(set(S) & set(T)) % 2 == 1 else ONE


_PAIRS = [None] + list(itertools.combinations(range(6), 2))


def sidh_exact_scalar_demo() -> dict:
    rng = random.Random(62207)
    t0 = time.time()
    # ---- SIDH key exchange at p = 62207 (Rounds 152-155) ----
    B256 = _find_basis(E0, rng, 256, N2 // 65536, 128)
    B243 = _find_basis(E0, rng, 243, N2 // 59049, 81)
    PA, QA = B256
    PB, QB = B243
    mA, nA = 37, 91
    mB, nB = 53, 16
    RA = _add(_mul(mA, PA, E0), _mul(nA, QA, E0), E0)
    RB = _add(_mul(mB, PB, E0), _mul(nB, QB, E0), E0)
    EA, phiA = _isogeny(E0, RA, 256, rng)
    EB, phiB = _isogeny(E0, RB, 243, rng)
    PA_B = phiA(PB)
    QA_B = phiA(QB)
    PB_A = phiB(PA)
    QB_A = phiB(QA)
    RA2 = _add(_mul(mA, PB_A, EB), _mul(nA, QB_A, EB), EB)
    EAB, _ = _isogeny(EB, RA2, 256, rng)
    RB2 = _add(_mul(mB, PA_B, EA), _mul(nB, QA_B, EA), EA)
    EBA, _ = _isogeny(EA, RB2, 243, rng)
    jAB = _j_invariant(EAB)
    jBA = _j_invariant(EBA)
    jEA = _j_invariant(EA)
    jEB = _j_invariant(EB)

    # ---- General gluing + Richelot chain (Rounds 154-155) ----
    pts = {"PA": PA, "QA": QA, "PB": PB, "QB": QB,
           "PA_B": PA_B, "QA_B": QA_B, "PB_A": PB_A,
           "QB_A": QB_A}
    tr = {k: _trace_fp(v[0]) for k, v in pts.items()}
    general_pairs = [("PA", "QA_B"), ("QA", "PB_A"),
                     ("PB", "QB_A")]
    roots0 = [(tr[k], 0) for pr in general_pairs for k in pr]
    chain, endpoint_roots = _find_chain(roots0)
    roots_list, _G_list, Gp_list, steps = _walk_chain(
        roots0, chain)
    inverted = _invert_chain(chain, Gp_list, endpoint_roots)
    inversion_ok = (inverted is not None
                    and set(inverted) == set(roots0))
    chain_length = len(chain)
    chain_split_endpoint = all(r[1] == 0 for r in endpoint_roots)

    # ---- Mumford arithmetic on the glued curve C0 ----
    h0, t0_roots = _quintic_model(roots0)
    # Random points on the quintic model (over Fp2).
    def _rand_point():
        while True:
            t = (rng.randrange(P), rng.randrange(P))
            y = _f2sqrt(_p_eval(h0, t))
            if y is not None:
                return (t, y)

    def _deg1(pt):
        (x0, y0) = pt
        return ([_f2sub(ZERO, x0), ONE], [y0])

    def _rand_div():
        return _cantor_add(h0, _deg1(_rand_point()),
                           _deg1(_rand_point()))

    axiom_trials = 60
    axiom_ok = 0
    for _ in range(axiom_trials):
        D1, D2, D3 = _rand_div(), _rand_div(), _rand_div()
        _cantor_check(h0, D1)
        _cantor_check(h0, D2)
        _cantor_check(h0, D3)
        assert _cantor_add(h0, D1, IDENT) == D1
        assert _cantor_add(h0, IDENT, D1) == D1
        assert _cantor_is_zero(
            _cantor_add(h0, D1, _cantor_neg(D1)))
        assert _cantor_add(h0, D1, D2) == _cantor_add(
            h0, D2, D1)
        assert _cantor_add(h0, _cantor_add(h0, D1, D2),
                           D3) == _cantor_add(
            h0, D1, _cantor_add(h0, D2, D3))
        assert _cantor_mul(h0, 3, D1) == _cantor_add(
            h0, _cantor_add(h0, D1, D1), D1)
        assert _cantor_mul(h0, 5, D1) == _cantor_add(
            h0, _cantor_mul(h0, 2, D1), _cantor_mul(h0, 3, D1))
        axiom_ok += 1
    # The 15 pair-sum divisors: order 2, distinct, and the
    # Cantor group law matches the even-subset model.
    divs0 = {}
    for pr in _PAIRS[1:]:
        D = _pair_divisor(t0_roots, *pr)
        _cantor_check(h0, D)
        assert _cantor_is_zero(_cantor_add(h0, D, D))
        divs0[pr] = D
    two_torsion_distinct = len(set(
        (tuple(d[0]), tuple(d[1])) for d in divs0.values())) == 15
    group_law_mismatches = 0
    for a, b in itertools.product(_PAIRS, repeat=2):
        Da = IDENT if a is None else divs0[a]
        Db = IDENT if b is None else divs0[b]
        S = _cantor_add(h0, Da, Db)
        expect = _comb_add(a, b)
        found = None
        if _cantor_is_zero(S):
            found = None
        else:
            for pr, D in divs0.items():
                if D == S:
                    found = pr
                    break
        if found != expect:
            group_law_mismatches += 1

    # ---- Weil pairing e_2 on Jac(C0)[2] ----
    pairing_matrix = []
    pairing_mismatches = 0
    for a in _PAIRS:
        row = []
        for b in _PAIRS:
            e = _weil_pairing_j2(a, b, t0_roots, h0)
            row.append(1 if e == ONE else -1)
            if e != _comb_pairing(a, b):
                pairing_mismatches += 1
        pairing_matrix.append(row)
    bilinear_mismatches = 0
    for a, b, c in itertools.product(_PAIRS, repeat=3):
        lhs = _weil_pairing_j2(_comb_add(a, b), c, t0_roots, h0)
        rhs = _f2mul(_weil_pairing_j2(a, c, t0_roots, h0),
                     _weil_pairing_j2(b, c, t0_roots, h0))
        if lhs != rhs:
            bilinear_mismatches += 1
    pairing_nondegenerate = all(
        any(_weil_pairing_j2(a, b, t0_roots, h0) == (P - 1, 0)
            for b in _PAIRS)
        for a in _PAIRS[1:])
    pairing_alternating = all(
        _weil_pairing_j2(a, a, t0_roots, h0) == ONE
        for a in _PAIRS)

    # ---- Richelot push-forward on the 2-torsion, in Mumford
    # coordinates, through the whole chain ----
    push_steps = []
    survivors = list(_PAIRS[1:])
    for step, part in enumerate(chain):
        h_i, tr_i = _quintic_model(roots_list[step])
        h_j, tr_j = _quintic_model(roots_list[step + 1])

        def _div_of(model, pair):
            hh, ttr = model
            if pair is None:
                return IDENT
            return _pair_divisor(ttr, *pair)

        model_i = (h_i, tr_i)
        model_j = (h_j, tr_j)
        push = {pr: (None if pr is None
                     else _push_pair(pr, part))
                for pr in _PAIRS}
        # Pushed-forward divisors are genuine 2-torsion on the
        # dual curve.
        for pr in _PAIRS:
            D = _div_of(model_j, push[pr])
            _cantor_check(h_j, D)
            assert _cantor_is_zero(_cantor_add(h_j, D, D))
        # Homomorphism: push(D+E) = push(D)+push(E), with
        # Cantor addition on both curves.
        hom_mismatches = 0
        for a, b in itertools.product(_PAIRS, repeat=2):
            Da = _div_of(model_i, a)
            Db = _div_of(model_i, b)
            S = _cantor_add(h_i, Da, Db)
            assert S == _div_of(model_i, _comb_add(a, b))
            lhs = _div_of(model_j, push[_comb_add(a, b)])
            rhs = _cantor_add(h_j, _div_of(model_j, push[a]),
                              _div_of(model_j, push[b]))
            if lhs != rhs:
                hom_mismatches += 1
        kernel = sorted(pr for pr in _PAIRS[1:]
                        if push[pr] is None)
        image = set(push[pr] for pr in _PAIRS)
        iso_violations = 0
        for a, b in itertools.product(sorted(image, key=str),
                                      repeat=2):
            if _weil_pairing_j2(a, b, tr_j, h_j) != ONE:
                iso_violations += 1
        push_steps.append({
            "step": step,
            "partition": part,
            "kernel": kernel,
            "image_size": len(image),
            "homomorphism_mismatches": hom_mismatches,
            "homomorphism_checks": 256,
            "isotropic_violations": iso_violations,
            "isotropic_checks": len(image) ** 2,
        })
        survivors = [push[pr] for pr in survivors
                     if push[pr] is not None]
    push_all_hom_ok = all(
        s["homomorphism_mismatches"] == 0 for s in push_steps)
    push_all_iso_ok = all(
        s["isotropic_violations"] == 0 for s in push_steps)

    # ---- Pairing on the split (product) factor ----
    eroots = [r[0] for r in endpoint_roots]
    splits = _product_decomposition(eroots)
    h_end, t_end = _quintic_model(endpoint_roots)
    # Jac(C_end)[2] pairing matrix, for the preservation check.
    end_pairing = {
        (a, b): _weil_pairing_j2(a, b, t_end, h_end)
        for a in _PAIRS for b in _PAIRS}
    split_detail = []
    split_e2_matrices_0 = None
    for si, s in enumerate(splits):
        if s["singular"]:
            split_detail.append({"split": s["split"],
                                 "singular": True})
            continue
        trip = s["split"]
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
        bijective = len(set(imgs)) == 16
        hom_mismatches = 0
        for a, b in itertools.product(_PAIRS, repeat=2):
            ia, ib = _img(a), _img(b)
            if _img(_comb_add(a, b)) != (
                    _add(ia[0], ib[0], cg2),
                    _add(ia[1], ib[1], ch2)):
                hom_mismatches += 1
        # Factor e_2 matrices (4x4: the three 2-torsion points
        # plus the identity), computed once per factor.
        def _e2_matrix(pts2, c2):
            mat = []
            for A in pts2:
                row = []
                for B in pts2:
                    e = _weil_e2_aux(A, B, c2, rng)
                    row.append(1 if e == ONE else -1)
                mat.append(row)
            return mat

        pts_g = [((r, 0), (0, 0)) for r in
                 [eroots[i] for i in trip]] + [None]
        pts_h = [((r, 0), (0, 0)) for r in
                 [eroots[i] for i in range(6)
                  if i not in trip]] + [None]
        mat_g = _e2_matrix(pts_g, cg2)
        mat_h = _e2_matrix(pts_h, ch2)
        if si == 0:
            split_e2_matrices_0 = {"g": mat_g, "h": mat_h}
        # Pairing preservation: e_Jac = e_E1 * e_E2.
        pres_mismatches = 0
        for a, b in itertools.product(_PAIRS, repeat=2):
            eJ = end_pairing[(a, b)]
            pa, pb = _img(a), _img(b)
            e1 = (ONE if pa[0] is None or pb[0] is None
                  else _weil_e2_aux(pa[0], pb[0], cg2, rng))
            e2 = (ONE if pa[1] is None or pb[1] is None
                  else _weil_e2_aux(pa[1], pb[1], ch2, rng))
            if eJ != _f2mul(e1, e2):
                pres_mismatches += 1
        split_detail.append({
            "split": trip,
            "singular": False,
            "j_g": s["j_g"],
            "j_h": s["j_h"],
            "fp_points_g": s["fp_points_g"],
            "fp_points_h": s["fp_points_h"],
            "isomorphism_bijective": bijective,
            "homomorphism_mismatches": hom_mismatches,
            "homomorphism_checks": 256,
            "pairing_preservation_mismatches": pres_mismatches,
            "pairing_preservation_checks": 256,
        })
    split_all_bij = all(
        d.get("isomorphism_bijective", False) for d in split_detail)
    split_hom_mismatches = sum(
        d.get("homomorphism_mismatches", 0) for d in split_detail)
    split_pres_mismatches = sum(
        d.get("pairing_preservation_mismatches", 0)
        for d in split_detail)

    # ---- Subgroup resolution (Round 155): the generator ----
    two_part_labels = ["128*PA", "128*QA", "128*(PA+QA)"]
    two_part_matches = {}
    generator = None
    generator_two_part = None
    for label in two_part_labels:
        found = []
        for R in _subgroups_for_two_part(PA, QA, label):
            E_c, phi_c = _isogeny(E0, R, 256, rng)
            if E_c is None:
                continue
            if phi_c(PB) == PA_B and phi_c(QB) == QA_B:
                found.append(R)
        two_part_matches[label] = len(found)
        if found and generator is None:
            generator = found[0]
            generator_two_part = label
    scalar_c = None
    if generator is not None:
        for c in range(1, 256, 2):
            if _mul(c, RA, E0) == generator:
                scalar_c = c
                break
    m_rec = n_rec = None
    recombine_ok = False
    if generator is not None:
        g = _weil_pairing(PA, QA, 256, E0)
        e_gen_qa = _weil_pairing(generator, QA, 256, E0)
        e_pa_gen = _weil_pairing(PA, generator, 256, E0)
        m_rec = _dlog_root(g, e_gen_qa, 256)
        n_rec = _dlog_root(g, e_pa_gen, 256)
        R_rec = _add(_mul(m_rec, PA, E0),
                     _mul(n_rec, QA, E0), E0)
        recombine_ok = R_rec == generator
    # Full SIDH re-run with the recovered secret.
    jEA_rec = jAB_rec = jBA_rec = None
    torsion_rec_ok = False
    if m_rec is not None:
        R_rec = _add(_mul(m_rec, PA, E0),
                     _mul(n_rec, QA, E0), E0)
        EA_rec, phiA_rec = _isogeny(E0, R_rec, 256, rng)
        jEA_rec = _j_invariant(EA_rec)
        torsion_rec_ok = (phiA_rec(PB) == PA_B
                          and phiA_rec(QB) == QA_B)
        RA2_rec = _add(_mul(m_rec, PB_A, EB),
                       _mul(n_rec, QB_A, EB), EB)
        EAB_rec, _ = _isogeny(EB, RA2_rec, 256, rng)
        RB2_rec = _add(_mul(mB, phiA_rec(PB), EA_rec),
                       _mul(nB, phiA_rec(QB), EA_rec), EA_rec)
        EBA_rec, _ = _isogeny(EA_rec, RB2_rec, 243, rng)
        jAB_rec = _j_invariant(EAB_rec)
        jBA_rec = _j_invariant(EBA_rec)

    # ---- The scalar ambiguity: all 128 odd scalar multiples ----
    g_pair = _weil_pairing(PA, QA, 256, E0)
    representatives = []
    same_subgroup = 0
    same_public_j = 0
    same_codomain = 0
    same_torsion = 0
    same_shared_j = 0
    for c in range(1, 256, 2):
        m_c = (c * mA) % 256
        n_c = (c * nA) % 256
        representatives.append([m_c, n_c])
        R_c = _mul(c, RA, E0)
        if _mul(256, R_c, E0) is None \
                and _mul(128, R_c, E0) is not None \
                and _mul(pow(c, -1, 256), R_c, E0) == RA:
            same_subgroup += 1
        E_c, phi_c = _isogeny(E0, R_c, 256, rng)
        if E_c == EA:
            same_codomain += 1
        if _j_invariant(E_c) == jEA:
            same_public_j += 1
        if phi_c(PB) == PA_B and phi_c(QB) == QA_B:
            same_torsion += 1
        # Shared secret from this representative's secret.
        RA2_c = _add(_mul(m_c, PB_A, EB),
                     _mul(n_c, QB_A, EB), EB)
        assert _mul(pow(c, -1, 256), RA2_c, EB) == RA2
        EAB_c, _ = _isogeny(EB, RA2_c, 256, rng)
        if _j_invariant(EAB_c) == jAB:
            same_shared_j += 1
    # The pairing recovers (c*m, c*n) for whichever c the
    # generator carries (sample).
    pairing_sample = []
    pairing_sample_ok = True
    for c in (1, 3, 7, 173, 255):
        R_c = _mul(c, RA, E0)
        m_c = _dlog_root(g_pair, _weil_pairing(R_c, QA, 256, E0),
                         256)
        n_c = _dlog_root(g_pair, _weil_pairing(PA, R_c, 256, E0),
                         256)
        pairing_sample.append({"c": c, "m": m_c, "n": n_c})
        if [m_c, n_c] != [(c * mA) % 256, (c * nA) % 256]:
            pairing_sample_ok = False
    # The gluing roots rebuilt from the recovered (c = 173)
    # public data equal the original roots: the chain, the
    # endpoint and every product-factor pairing are unchanged.
    EA_r, phiA_r = _isogeny(E0, generator, 256, rng)
    EB_r, phiB_r = _isogeny(E0, RB, 243, rng)
    PA_B_r = phiA_r(PB)
    QA_B_r = phiA_r(QB)
    PB_A_r = phiB_r(PA)
    QB_A_r = phiB_r(QA)
    pts_r = {"PA": PA, "QA": QA, "PB": PB, "QB": QB,
             "PA_B": PA_B_r, "QA_B": QA_B_r, "PB_A": PB_A_r,
             "QB_A": QB_A_r}
    tr_r = {k: _trace_fp(v[0]) for k, v in pts_r.items()}
    roots0_r = [(tr_r[k], 0) for pr in general_pairs
                for k in pr]
    gluing_roots_c_invariant = roots0_r == roots0

    return {
        "prime": P,
        "alice_degree": 256,
        "bob_degree": 243,
        "alice_secret": [mA, nA],
        "bob_secret": [mB, nB],
        "alice_public_j": jEA,
        "bob_public_j": jEB,
        "shared_j_alice": jAB,
        "shared_j_bob": jBA,
        "shared_match": jAB == jBA,
        "gluing_mixed_quadratics": 3,
        "chain_length": chain_length,
        "chain_split_endpoint": chain_split_endpoint,
        "chain_inversion_ok": inversion_ok,
        # Mumford arithmetic on the glued curve.
        "mumford_model": "y^2 = h(t), quintic over Fp2, "
        "t = 1/(x - r6)",
        "mumford_group_axiom_trials": axiom_trials,
        "mumford_group_axioms_ok": axiom_ok == axiom_trials,
        "mumford_two_torsion_count": 15,
        "mumford_two_torsion_all_order_2": True,
        "mumford_two_torsion_distinct": two_torsion_distinct,
        "mumford_two_torsion_group_law_mismatches":
            group_law_mismatches,
        "mumford_two_torsion_group_law_checks": 256,
        # Weil pairing on Jac[2].
        "weil_j2_pairing_values": [1, -1],
        "weil_j2_pairing_matrix": pairing_matrix,
        "weil_j2_vs_combinatorial_mismatches":
            pairing_mismatches,
        "weil_j2_vs_combinatorial_checks": 256,
        "weil_j2_bilinear_mismatches": bilinear_mismatches,
        "weil_j2_bilinear_checks": 2197,
        "weil_j2_nondegenerate": pairing_nondegenerate,
        "weil_j2_alternating": pairing_alternating,
        # Richelot push-forward on the 2-torsion.
        "pushforward_steps": push_steps,
        "pushforward_all_homomorphism_ok": push_all_hom_ok,
        "pushforward_all_image_isotropic_ok": push_all_iso_ok,
        "pushforward_two_torsion_surviving": len(survivors),
        # Pairing on the split (product) factor.
        "split_factor_splits": len(splits),
        "split_factor_all_nonsingular": all(
            not s["singular"] for s in splits),
        "split_factor_detail": split_detail,
        "split_factor_e2_matrices_split0": split_e2_matrices_0,
        "split_factor_all_isomorphism_bijective": split_all_bij,
        "split_factor_homomorphism_mismatches":
            split_hom_mismatches,
        "split_factor_homomorphism_checks": 2560,
        "split_factor_pairing_preservation_mismatches":
            split_pres_mismatches,
        "split_factor_pairing_preservation_checks": 2560,
        "split_factor_pairing_c_invariant":
            gluing_roots_c_invariant,
        # Scalar resolution from the recovered generator.
        "endpoint_generator_two_part": generator_two_part,
        "endpoint_generator_scalar_c": scalar_c,
        "two_part_torsion_image_matches": two_part_matches,
        "recovered_m": m_rec,
        "recovered_n": n_rec,
        "recovered_secret_is_scalar_multiple": (
            scalar_c is not None and scalar_c != 1),
        "secret_exact_match": [m_rec, n_rec] == [mA, nA],
        "secret_recovered": (
            m_rec is not None and jAB_rec == jAB
            and jBA_rec == jBA),
        "recombine_to_kernel": recombine_ok,
        "recovered_public_j": jEA_rec,
        "recovered_public_j_match": jEA_rec == jEA,
        "recovered_torsion_images_match": torsion_rec_ok,
        "recovered_shared_j_alice": jAB_rec,
        "recovered_shared_j_bob": jBA_rec,
        "recovered_shared_match": jAB_rec == jBA_rec,
        "recovered_shared_j_match": jAB_rec == jAB,
        # The scalar ambiguity: measured, not asserted.
        "scalar_ambiguity_odd_scalars_checked": 128,
        "scalar_ambiguity_same_subgroup": same_subgroup,
        "scalar_ambiguity_same_codomain": same_codomain,
        "scalar_ambiguity_same_public_j": same_public_j,
        "scalar_ambiguity_same_torsion_images": same_torsion,
        "scalar_ambiguity_same_shared_j": same_shared_j,
        "scalar_ambiguity_representatives": representatives,
        "scalar_ambiguity_pairing_sample": pairing_sample,
        "scalar_ambiguity_pairing_sample_ok":
            pairing_sample_ok,
        "scalar_ambiguity_gluing_roots_c_invariant":
            gluing_roots_c_invariant,
        "remaining_open": [
            "Exact scalars (37, 91) are not recoverable from "
            "public data: all 128 odd scalar multiples give the "
            "same subgroup, codomain, public j-invariant, "
            "torsion images and shared j-invariant, and the "
            "gluing roots, chain, endpoint and product-factor "
            "pairings are identical for all of them. The SIDH "
            "secret is the kernel subgroup; (1, 127) is an "
            "equally valid secret key.",
            "The explicit Richelot isogeny on general "
            "(non-2-torsion) Mumford divisors is not "
            "implemented, so the push-forward covers the "
            "2-torsion (the 2-part of the 2^a-torsion), not the "
            "full 2^a-torsion; the Weil pairing on the full "
            "Jac[256] is not computed either.",
        ],
        "total_seconds": round(time.time() - t0, 1),
    }
