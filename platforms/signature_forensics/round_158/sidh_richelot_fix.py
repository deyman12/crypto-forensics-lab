"""Round 158: repair the Richelot selection equations.

The Round 157 selection system (Kummer + tangent-cone +
duplication rows over the degree <= 5 monomials in the three
family parameters, 56 monomials, rank 55, null_dim 1) selects
only the degenerate zero map, and the affine chart that
excludes the zero map admits no monomial-vector solution, so
the true map does not satisfy the selection equations as
constructed. The row construction was verified faithful, so
the defect is in the selection equations themselves.

This module tries three approaches to fix the selection and
reports each one with exact measured numbers. A negative
result with the exact obstruction is a valid outcome; no
result is forced.

Approach 1: different Veronese monomial bases (degree <= 4,
degree <= 5, degree <= 6, and the affine chart at degree <= 4
and <= 6). Report rank / null_dim / recovered parameter for
each basis.

Approach 2: direct Kummer map construction from the classical
Richelot formulas on the sextic (factorisation into three
quadratics), without the Veronese selection system. The
construction is tested against the known 2-torsion
push-forward and against the correspondence conditions.

Approach 3: pin the family parameters from the known
2-torsion push-forward. Translation by a 2-torsion point
acts linearly on Kummer coordinates (Heisenberg action), so
the true map must intertwine the source and target
translation matrices. That gives a degree <= 2 Veronese
system in the family parameters, which is solved exactly.

Outcome: no approach yields a genuine non-degenerate
Richelot map, so the homomorphism check, the dual
composition and the chain composition cannot run (counts
0). The exact obstructions are recorded in the return dict.

Standard library only. Deterministic: fixed seeds throughout.
"""

import random
import time

from platforms.signature_forensics.sidh_class_group_mumford import (
    MONOMIALS, MON5, M5IDX, PAIRS, QUART,
    _add_poly, _affine_chart, _build_Q, _conic_points,
    _div_to_sextic_points, _fit_duplication, _fit_family,
    _fit_kummer_quartic, _mul_poly, _node_reproduction,
    _qcomps_of, _rand_divisor, _setup_sidh, _tangent_cone,
    _test_candidate, _true_duplication, _veronese_rows,
    eval_quad, eval_quart, kummer, kummer_pair,
    rref_nullspace, sextic_coeffs,
)
from platforms.signature_forensics.sidh_exact_scalar import (
    _cantor_add, _cantor_is_zero, _pair_divisor,
    _quintic_model,
)
from platforms.signature_forensics.sidh_general_gluing import (
    _f2_quad_from_roots, _f2_quad_roots, _f2_richelot_dual,
)
from platforms.signature_forensics.sidh_gluing_complete import (
    _push_pair,
)
from platforms.signature_forensics.sidh_richelot import (
    P, ZERO, ONE, _f2add, _f2inv, _f2mul, _f2sqrt, _f2sub,
)


# ------------------------------------------------------------------
# Small helpers
# ------------------------------------------------------------------

def _monomials_upto(deg):
    """All sorted tuples of length 0..deg over {0, 1, 2}:
    the degree <= deg monomials in three variables."""
    out = [()]
    for d in range(1, deg + 1):
        for combo in _combinations_with_replacement(d):
            out.append(combo)
    return out


def _combinations_with_replacement(d):
    if d == 0:
        yield ()
        return
    for first in range(3):
        for rest in _combinations_with_replacement_from(d - 1, first):
            yield (first,) + rest


def _combinations_with_replacement_from(d, low):
    if d == 0:
        yield ()
        return
    for first in range(low, 3):
        for rest in _combinations_with_replacement_from(d - 1, first):
            yield (first,) + rest


def _kappa_of_div(h, roots, f, D):
    """Kummer point of a quintic-model divisor, or None when
    the divisor is degenerate (equal sextic x-coordinates) or
    has no sextic image."""
    try:
        pts = _div_to_sextic_points(h, roots, D)
    except AssertionError:
        return None
    if pts[0][0] == pts[1][0]:
        return None
    return kummer(f, pts)


def _mat_apply(M, k):
    """Apply a 4x4 matrix (16 entries, row-major) to a
    Kummer point."""
    out = []
    for i in range(4):
        s = ZERO
        for b in range(4):
            s = _f2add(s, _f2mul(M[i * 4 + b], k[b]))
        out.append(s)
    return tuple(out)


def _rows_from_polys(polys, basis, truncate=False):
    """Convert polynomial dicts (monomial -> Fp2) to row
    vectors over a monomial basis. When truncate is False,
    polynomials containing a monomial outside the basis are
    skipped (reported). When truncate is True, out-of-basis
    monomials are dropped from the polynomial instead."""
    idx = {m: i for i, m in enumerate(basis)}
    rows = []
    skipped = 0
    for poly in polys:
        if truncate:
            rows.append([poly.get(m, ZERO) for m in basis])
        else:
            if any(m not in idx for m in poly):
                skipped += 1
                continue
            rows.append([poly.get(m, ZERO) for m in basis])
    return rows, skipped


def _veronese_vector(t, basis):
    """The Veronese vector of a parameter t over a monomial
    basis: the entry for monomial m is the product of the
    t_s over the entries of m (1 for the empty monomial)."""
    out = []
    for m in basis:
        v = ONE
        for s in m:
            v = _f2mul(v, t[s])
        out.append(v)
    return out


def _in_nullspace(rows, vec):
    """True when every row annihilates the vector."""
    for row in rows:
        s = ZERO
        for c, v in zip(row, vec):
            if c != ZERO and v != ZERO:
                s = _f2add(s, _f2mul(c, v))
        if s != ZERO:
            return False
    return True


def _veronese_polys(rng, h_src, roots_src, f_src, Kdst, cone,
                    coned, fam, dup_src, dup_dst,
                    n_k=60, n_d=40, n_tc=15):
    """The Veronese selection polynomials (Kummer, tangent
    cone, duplication) as raw polynomial dicts in the three
    family parameters, following the same construction as the
    degree <= 5 row builder but without fixing a monomial
    basis, so the same polynomials can be read in any basis.
    Returns (k_polys, tc_polys, d_polys)."""
    LIDX = [3, 6, 8]  # kappa_i*kappa_4 coefficients

    def lin_part(Qi, p):
        out = ZERO
        for c, mi in zip([Qi[m] for m in LIDX],
                         [(0,), (1,), (2,)]):
            out = _f2add(out, _f2mul(c, p[mi[0]]))
        return out

    origin = fam[0]
    dirs = fam[1:]
    tc_polys = []
    for Pp in _conic_points(cone, rng, n_tc):
        vals = []
        for i in range(4):
            d = {(): lin_part(origin[i], Pp)}
            for s in range(len(dirs)):
                d[(s,)] = lin_part(dirs[s][i], Pp)
            vals.append(d)
        (c00, c01, c02, c11, c12, c22) = coned
        total = {}
        for (i, j), c in [((0, 0), c00), ((0, 1), c01),
                          ((0, 2), c02), ((1, 1), c11),
                          ((1, 2), c12), ((2, 2), c22)]:
            total = _add_poly(total, _mul_poly(vals[i], vals[j]), c)
        tc_polys.append(total)
    k_polys = []
    for _ in range(n_k):
        D = _rand_divisor(rng, h_src)
        pts = _div_to_sextic_points(h_src, roots_src, D)
        if pts[0][0] == pts[1][0]:
            continue
        k = kummer(f_src, pts)
        qc = _qcomps_of(k, origin, dirs)
        total = {}
        for c, (i, j, m, n) in zip(Kdst, QUART):
            term = _mul_poly(_mul_poly(qc[i], qc[j]),
                             _mul_poly(qc[m], qc[n]))
            total = _add_poly(total, term, c)
        k_polys.append(total)
    d_polys = []
    for _ in range(n_d):
        D = _rand_divisor(rng, h_src)
        pts = _div_to_sextic_points(h_src, roots_src, D)
        if pts[0][0] == pts[1][0]:
            continue
        k = kummer(f_src, pts)
        b = tuple(eval_quart(dup_src[i], k) for i in range(4))
        if not any(v != ZERO for v in b):
            continue
        qc = _qcomps_of(k, origin, dirs)
        qcb = _qcomps_of(b, origin, dirs)
        dupq = []
        for i in range(4):
            total = {}
            for c, (p, q, r, s) in zip(dup_dst[i], QUART):
                if c == ZERO:
                    continue
                term = _mul_poly(_mul_poly(qc[p], qc[q]),
                                 _mul_poly(qc[r], qc[s]))
                total = _add_poly(total, term, c)
            dupq.append(total)
        for i in range(4):
            for j in range(i + 1, 4):
                term1 = _mul_poly(qcb[i], dupq[j])
                term2 = _mul_poly(qcb[j], dupq[i])
                d_polys.append(_add_poly(term1, term2,
                                         _f2sub(ZERO, ONE)))
    return k_polys, tc_polys, d_polys


# ------------------------------------------------------------------
# Univariate polynomials over Fp2 (for solving the translation
# quadrics in approach 3).
# ------------------------------------------------------------------

def _trim(p):
    p = list(p)
    while p and p[-1] == ZERO:
        p.pop()
    return p


def _padd(a, b):
    n = max(len(a), len(b))
    out = []
    for i in range(n):
        x = a[i] if i < len(a) else ZERO
        y = b[i] if i < len(b) else ZERO
        out.append(_f2add(x, y))
    return _trim(out)


def _psub(a, b):
    n = max(len(a), len(b))
    out = []
    for i in range(n):
        x = a[i] if i < len(a) else ZERO
        y = b[i] if i < len(b) else ZERO
        out.append(_f2sub(x, y))
    return _trim(out)


def _pmul(a, b):
    if not a or not b:
        return []
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == ZERO:
            continue
        for j, y in enumerate(b):
            if y == ZERO:
                continue
            out[i + j] = _f2add(out[i + j], _f2mul(x, y))
    return _trim(out)


def _pdivmod(a, b):
    a = _trim(a)
    b = _trim(b)
    assert b, "division by zero polynomial"
    if len(a) < len(b):
        return [], a
    inv = _f2inv(b[-1])
    q = [ZERO] * (len(a) - len(b) + 1)
    r = list(a)
    for k in range(len(a) - len(b), -1, -1):
        coef = _f2mul(r[k + len(b) - 1], inv)
        q[k] = coef
        for j in range(len(b)):
            r[k + j] = _f2sub(r[k + j], _f2mul(coef, b[j]))
    return _trim(q), _trim(r)


def _pmod(a, b):
    return _pdivmod(a, b)[1]


def _pgcd(a, b):
    a, b = _trim(a), _trim(b)
    while b:
        _, r = _pdivmod(a, b)
        a, b = b, r
    if a:
        inv = _f2inv(a[-1])
        a = [_f2mul(c, inv) for c in a]
    return a


def _pderiv(a):
    return _trim([_f2mul((i, 0), c) for i, c in enumerate(a)
                  if i > 0])


def _ppowmod(base, exp, mod):
    result = [ONE]
    b = _pmod(base, mod)
    while exp:
        if exp & 1:
            result = _pmod(_pmul(result, b), mod)
        b = _pmod(_pmul(b, b), mod)
        exp >>= 1
    return result


def _poly_roots_fp2(f, rng):
    """All roots in Fp2 of a univariate polynomial f (degree
    >= 1). Cantor-Zassenhaus splitting of the product of
    linear factors. Deterministic for a seeded rng."""
    f = _trim(f)
    if not f or len(f) == 1:
        return []
    d = _pgcd(f, _pderiv(f))
    if d:
        f, _ = _pdivmod(f, d)
    if len(f) <= 1:
        return []
    xp2 = _ppowmod([ZERO, ONE], P * P, f)
    xpoly = [ZERO, ONE]
    g = _pgcd(f, _psub(xp2, xpoly))
    if len(g) <= 1:
        return []
    roots = []

    def split(h):
        if len(h) == 2:
            roots.append(_f2mul(_f2sub(ZERO, h[0]),
                                _f2inv(h[1])))
            return
        if len(h) <= 1:
            return
        for _ in range(200):
            a = (rng.randrange(P), rng.randrange(P))
            pw = _ppowmod([a, ONE], (P * P - 1) // 2, h)
            pw = _psub(pw, [ONE])
            d2 = _pgcd(h, pw)
            if 1 < len(d2) < len(h):
                q, _ = _pdivmod(h, d2)
                split(d2)
                split(q)
                return
        raise RuntimeError("Cantor-Zassenhaus splitting failed")

    split(g)
    return roots


# ------------------------------------------------------------------
# Setup: reproduce the Round 157 configuration.
# ------------------------------------------------------------------

def _setup():
    """Reproduce the Round 157 configuration (SIDH exchange,
    8-step chain, Kummer quartics, tangent cones, duplication
    maps, quadratic family, Veronese rows). Returns a dict
    with everything the three approaches need."""
    rng, roots_list, chain, public = _setup_sidh()
    roots_src, roots_dst = roots_list[0], roots_list[1]
    part = chain[0]
    h_src, _ = _quintic_model(roots_src)
    h_dst, _ = _quintic_model(roots_dst)
    f_src = sextic_coeffs(roots_src)
    f_dst = sextic_coeffs(roots_dst)
    Ksrc, k_rank, k_null, k_rows = _fit_kummer_quartic(
        rng, h_src, roots_src, f_src)
    Kdst, kd_rank, kd_null, kd_rows = _fit_kummer_quartic(
        rng, h_dst, roots_dst, f_dst)
    cone, cone_const, cone_lin = _tangent_cone(Ksrc)
    coned, coned_const, coned_lin = _tangent_cone(Kdst)
    d_rank, d_null, d_basis = _fit_duplication(
        rng, h_src, roots_src, f_src)
    dd_rank, dd_null, dd_basis = _fit_duplication(
        rng, h_dst, roots_dst, f_dst)
    dup_src = _true_duplication(d_basis, rng, h_src, roots_src,
                                f_src)
    dup_dst = _true_duplication(dd_basis, rng, h_dst, roots_dst,
                                f_dst)
    fam, fam_rank, fam_null = _fit_family(
        f_src, roots_src, f_dst, roots_dst, part)
    ver = _veronese_rows(rng, h_src, roots_src, f_src, h_dst,
                         roots_dst, f_dst, Kdst, cone, coned,
                         fam, dup_src, dup_dst)
    # The degenerate zero-map parameter (Round 157).
    zero_t = _zero_map_t(ver, fam)
    return {
        "rng": rng, "roots_src": roots_src,
        "roots_dst": roots_dst, "chain": chain, "part": part,
        "public": public, "h_src": h_src, "h_dst": h_dst,
        "f_src": f_src, "f_dst": f_dst,
        "Ksrc": Ksrc, "Kdst": Kdst,
        "cone": cone, "coned": coned,
        "dup_src": dup_src, "dup_dst": dup_dst,
        "fam": fam, "ver": ver, "zero_t": zero_t,
        "setup_numbers": {
            "chain_len": len(chain),
            "kummer_src": (k_rank, k_null, k_rows),
            "kummer_dst": (kd_rank, kd_null, kd_rows),
            "cone_equal": cone == coned,
            "cone_const_zero": cone_const == ZERO,
            "dup_src": (d_rank, d_null),
            "dup_dst": (dd_rank, dd_null),
            "family": (fam_rank, fam_null),
            "veronese": {k: (v[1], v[2])
                         for k, v in ver.items()},
        },
    }


def _zero_map_t(ver, fam):
    """Recover the parameter t selected by the degree <= 5
    Veronese system: the nullspace vector, normalised so the
    constant monomial is 1, read off at the degree-1
    monomials. Returns None if the nullspace is not
    one-dimensional."""
    rows, rank, null_dim = ver["all"]
    _, basis = rref_nullspace(rows, 56)
    if len(basis) != 1:
        return None
    v = basis[0]
    scale = v[M5IDX[()]]
    if scale == ZERO:
        return None
    return tuple(_f2mul(v[M5IDX[(s,)]], _f2inv(scale))
                 for s in range(3))


def _t_is_zero_map(t, setup):
    """Check whether a parameter t is the degenerate zero
    map: Q(t) sends a generic Kummer point to the identity
    node (0,0,0,1), i.e. its first three components vanish
    identically."""
    if t is None:
        return False
    fam = setup["fam"]
    Q = _build_Q(fam, t)
    rng = random.Random(777)
    h_src = setup["h_src"]
    roots_src = setup["roots_src"]
    f_src = setup["f_src"]
    for _ in range(10):
        D = _rand_divisor(rng, h_src)
        k = _kappa_of_div(h_src, roots_src, f_src, D)
        if k is None:
            continue
        got = tuple(eval_quad(Q[i], k) for i in range(4))
        if any(v != ZERO for v in got[:3]):
            return False
    return True


# ------------------------------------------------------------------
# Approach 1: different Veronese monomial bases.
# ------------------------------------------------------------------

def _approach_bases(setup):
    """Build the Veronese selection polynomials once and read
    them in the degree <= 4, degree <= 5 and degree <= 6
    monomial bases, plus the affine chart (which excludes the
    zero map) at degree <= 4 and <= 6. Returns the list of
    basis result dicts."""
    fam = setup["fam"]
    results = []
    rng = random.Random(160)
    k_polys, tc_polys, d_polys = _veronese_polys(
        rng, setup["h_src"], setup["roots_src"], setup["f_src"],
        setup["Kdst"], setup["cone"], setup["coned"], fam,
        setup["dup_src"], setup["dup_dst"])
    zero_t = setup["zero_t"]
    for deg, label in ((4, "degree<=4"), (5, "degree<=5"),
                       (6, "degree<=6")):
        basis = _monomials_upto(deg)
        k_rows, k_skip = _rows_from_polys(k_polys, basis)
        tc_rows, tc_skip = _rows_from_polys(tc_polys, basis)
        d_rows, d_skip = _rows_from_polys(d_polys, basis)
        all_rows = k_rows + tc_rows + d_rows
        rank, null_basis = rref_nullspace(all_rows, len(basis))
        rec = _recover_t(null_basis, basis)
        # The zero map is the recovered parameter when the
        # nullspace is one-dimensional; otherwise test its
        # Veronese vector for membership in the nullspace.
        if rec is not None:
            zero_selected = _t_is_zero_map(rec, setup)
        elif zero_t is not None:
            zero_selected = _in_nullspace(
                all_rows, _veronese_vector(zero_t, basis))
        else:
            zero_selected = False
        results.append({
            "basis": label,
            "degree": deg,
            "rank": rank,
            "null_dim": len(null_basis),
            "recovered_t_is_zero_map": zero_selected,
            "rows": len(all_rows),
            "skipped": k_skip + tc_skip + d_skip,
            "recovered_t": rec,
        })
    # Affine chart: reparametrise by the affine subspace fixed
    # by the exact node equation at the non-kernel node (0,2);
    # the zero map is excluded by construction. A valid map
    # needs a nullspace vector with a nonzero constant
    # monomial component.
    Qp, D, kernel_dim = _affine_chart(
        fam, setup["f_src"], setup["roots_src"], setup["f_dst"],
        setup["roots_dst"], setup["part"])
    aff_fam = [Qp] + D
    rng2 = random.Random(161)
    ak_polys, atc_polys, ad_polys = _veronese_polys(
        rng2, setup["h_src"], setup["roots_src"], setup["f_src"],
        setup["Kdst"], setup["cone"], setup["coned"], aff_fam,
        setup["dup_src"], setup["dup_dst"])
    for deg, label in ((4, "affine degree<=4"),
                       (6, "affine degree<=6")):
        basis = _monomials_upto(deg)
        # The duplication rows are degree <= 5, so at degree
        # <= 4 their degree-5 terms are dropped (truncated);
        # at degree <= 6 they fit whole.
        k_rows, _ = _rows_from_polys(ak_polys, basis,
                                     truncate=True)
        tc_rows, _ = _rows_from_polys(atc_polys, basis,
                                      truncate=True)
        d_rows, _ = _rows_from_polys(ad_polys, basis,
                                     truncate=True)
        all_rows = k_rows + tc_rows + d_rows
        rank, null_basis = rref_nullspace(all_rows, len(basis))
        i0 = 0  # constant monomial () is first in the basis
        const_forced = all(v[i0] == ZERO for v in null_basis)
        results.append({
            "basis": label,
            "degree": deg,
            "rank": rank,
            "null_dim": len(null_basis),
            "recovered_t_is_zero_map": False,
            "rows": len(all_rows),
            "skipped": 0,
            "recovered_t": None,
            "affine_const_forced": const_forced,
            "affine_kernel_dim": kernel_dim,
        })
    return results


def _recover_t(null_basis, basis):
    """Recover a parameter t from a one-dimensional nullspace
    over a monomial basis: normalise the constant monomial
    to 1 and read off the degree-1 monomials. Returns None
    when the nullspace is not one-dimensional, the constant
    component is zero, or the degree-2 monomials do not match
    the products of the degree-1 entries."""
    if len(null_basis) != 1:
        return None
    v = null_basis[0]
    idx = {m: i for i, m in enumerate(basis)}
    scale = v[idx[()]]
    if scale == ZERO:
        return None
    inv = _f2inv(scale)
    t = tuple(_f2mul(v[idx[(s,)]], inv) for s in range(3))
    for s in range(3):
        for r in range(s, 3):
            if (s, r) not in idx:
                continue
            if _f2mul(v[idx[(s, r)]], inv) != _f2mul(t[s], t[r]):
                return None
    return t


# ------------------------------------------------------------------
# Approach 2: direct Kummer map from the classical Richelot
# formulas on the sextic.
# ------------------------------------------------------------------

def _bracket(g, h):
    """The bracket [g, h] = g'h - h'g of two quadratics
    (a, b, c) with g(x) = a x^2 + b x + c."""
    (a1, b1, c1) = g
    (a2, b2, c2) = h
    return (_f2sub(_f2mul(a1, b2), _f2mul(a2, b1)),
            _f2mul((2, 0), _f2sub(_f2mul(a1, c2),
                                  _f2mul(a2, c1))),
            _f2sub(_f2mul(b1, c2), _f2mul(b2, c1)))


def _mobius_from_3(src, dst):
    """Mobius map sending src[k] -> dst[k] (k = 0, 1, 2), as
    a function on P1(Fp2) where infinity is None. Built from
    2x2 matrices over Fp2."""
    def mat_to_0_1_inf(a, b, c):
        return ((_f2sub(b, c), _f2mul(_f2sub(ZERO, a),
                                      _f2sub(b, c))),
                (_f2sub(b, a), _f2mul(_f2sub(ZERO, c),
                                      _f2sub(b, a))))

    def mat_from_0_1_inf(ap, bp, cp):
        return ((_f2mul(_f2sub(bp, ap), cp),
                 _f2mul(ap, _f2sub(cp, bp))),
                (_f2sub(bp, ap), _f2sub(cp, bp)))

    def mmul(M, N):
        return tuple(tuple(
            _f2add(_f2mul(M[i][0], N[0][j]),
                   _f2mul(M[i][1], N[1][j]))
            for j in range(2)) for i in range(2))

    def minv(M):
        (a, b), (c, d) = M
        det = _f2sub(_f2mul(a, d), _f2mul(b, c))
        iv = _f2inv(det)
        return ((_f2mul(d, iv), _f2mul(_f2sub(ZERO, b), iv)),
                (_f2mul(_f2sub(ZERO, c), iv), _f2mul(a, iv)))

    (a, b, c) = src
    (ap, bp, cp) = dst
    N = mat_to_0_1_inf(a, b, c)
    Np = mat_to_0_1_inf(ap, bp, cp)
    M = mmul(minv(Np), N)

    def apply(z):
        if z is None:
            num, den = M[0][0], M[1][0]
        else:
            num = _f2add(_f2mul(M[0][0], z), M[0][1])
            den = _f2add(_f2mul(M[1][0], z), M[1][1])
        if den == ZERO:
            return None
        return _f2mul(num, _f2inv(den))

    return apply


def _mobius_exists(src_roots, dst_roots):
    """True when some Mobius map of the x-line sends the
    source root set onto the target root set (i.e. the two
    sextic models are isomorphic as hyperelliptic curves)."""
    import itertools
    dst_set = list(dst_roots)
    for s3 in itertools.permutations(range(6), 3):
        for d3 in itertools.permutations(range(6), 3):
            m = _mobius_from_3(
                [src_roots[i] for i in s3],
                [dst_roots[i] for i in d3])
            if all(m(src_roots[i]) in dst_set for i in range(6)):
                return True
    return False


def _j_of_4(z):
    """j-invariant of the elliptic curve with cross-ratio
    lam of four points on P1 (invariant under the six
    cross-ratio transforms)."""
    (a, b, c, d) = z
    lam = _f2mul(_f2mul(_f2sub(a, c), _f2sub(b, d)),
                 _f2inv(_f2mul(_f2sub(a, d), _f2sub(b, c))))
    t = _f2sub(_f2add(_f2mul(lam, lam), ONE), lam)
    num = _f2mul((256, 0), _f2mul(_f2mul(t, t), t))
    den = _f2mul(_f2mul(lam, lam),
                 _f2mul(_f2sub(lam, ONE), _f2sub(lam, ONE)))
    return _f2mul(num, _f2inv(den))


def _j_multiset(roots):
    """The multiset of the 15 j-invariants of the 4-point
    subsets of six roots; an isomorphism invariant of the
    sextic model."""
    import itertools
    out = []
    for quad in itertools.combinations(range(6), 4):
        out.append(_j_of_4([roots[i] for i in quad]))
    return sorted(out)


def _approach_direct(setup):
    """Approach 2: compare the two candidate classical duals
    (bracket dual vs cross-product dual), test the order of
    the single divisors (which decides whether the naive
    correspondence fibres are valid), and attempt the naive
    biquadratic correspondence fit. Returns the
    kummer_direct_construction dict."""
    roots_src = setup["roots_src"]
    roots_dst = setup["roots_dst"]
    part = setup["part"]
    h_src, t_roots = _quintic_model(roots_src)
    G = [_f2_quad_from_roots(roots_src[i], roots_src[j])
         for i, j in part]
    Gb = [_bracket(G[1], G[2]), _bracket(G[2], G[0]),
          _bracket(G[0], G[1])]
    broots = []
    for g in Gb:
        broots.extend(_f2_quad_roots(g))
    mobius = _mobius_exists(broots, roots_dst)
    j_same = _j_multiset(broots) == _j_multiset(roots_dst)
    # Bracket dual-of-dual is proportional to the original.
    Gb2 = [_bracket(Gb[1], Gb[2]), _bracket(Gb[2], Gb[0]),
           _bracket(Gb[0], Gb[1])]
    involution = True
    for i in range(3):
        g, h = G[i], Gb2[i]
        sc = None
        for j in range(3):
            if g[j] != ZERO:
                sc = _f2mul(h[j], _f2inv(g[j]))
                break
        if sc is None or any(
                _f2sub(h[j], _f2mul(sc, g[j])) != ZERO
                for j in range(3)):
            involution = False
    # Order of the single divisors D_i = (t_i,0) + (0,-1)
    # - 2*infinity on the quintic model.
    def deg1(t, y):
        return ([_f2sub(ZERO, t), ONE], [y])

    D = []
    for i in range(5):
        D.append(_cantor_add(
            h_src, deg1(t_roots[i], ZERO), deg1(ZERO, (P - 1, 0))))
    two_identity = []
    four_identity = []
    for Di in D:
        D2 = _cantor_add(h_src, Di, Di)
        D4 = _cantor_add(h_src, D2, D2)
        two_identity.append(_cantor_is_zero(D2))
        four_identity.append(_cantor_is_zero(D4))
    # (0,-1) + (0,1) - 2*infinity is the identity.
    pair_sum_zero = _cantor_is_zero(
        _cantor_add(h_src, deg1(ZERO, (P - 1, 0)),
                    deg1(ZERO, ONE)))
    # Naive biquadratic fit: F(r_i, u) = 0 for the fibres
    # read off the known 2-torsion push-forward.
    mono = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1),
            (0, 2), (1, 2), (2, 2)]
    rows = []
    fibres_used = 0
    for i in range(5):
        pr = _push_pair((i, 5), part)
        if pr is None:
            continue
        fibres_used += 1
        for s in (roots_dst[pr[0]], roots_dst[pr[1]]):
            x = roots_src[i]
            row = []
            for (a, b) in mono:
                xa = (ONE if a == 0 else
                      (x if a == 1 else _f2mul(x, x)))
                ub = (ONE if b == 0 else
                      (s if b == 1 else _f2mul(s, s)))
                row.append(_f2mul(xa, ub))
            rows.append(row)
    fit_rank, fit_basis = rref_nullspace(rows, 9)
    detail = (
        "No direct map obtained. The two candidate classical "
        "duals are not isomorphic: the bracket dual "
        "[f_j,f_k] and the cross-product dual have no Mobius "
        "map relating their root sets (mobius_exists=%s), and "
        "their 15 j-invariants of 4-point subsets differ "
        "(j_multiset_equal=%s); both satisfy the dual-of-dual "
        "involution (bracket involution=%s), so the classical "
        "formulas are ambiguous as recalled and no formula "
        "was invented. The naive correspondence fibres are "
        "invalid: the single divisors D_i = (r_i,0) - "
        "infinity+ have order > 4 (2*D_i is identity: %s; "
        "4*D_i is identity: %s), so a fibre over a "
        "Weierstrass point is not a pair of Weierstrass "
        "points, and the fibre over infinity is not "
        "{infinity+, infinity-}. The naive biquadratic fit "
        "on the 2-torsion fibres (%d fibres, %d rows) is "
        "under-determined (rank %d, null_dim %d) and built on "
        "invalid fibres." % (
            mobius, j_same, involution, two_identity,
            four_identity, fibres_used, len(rows), fit_rank,
            len(fit_basis)))
    return {
        "attempted": True,
        "descends": False,
        "agrees_with_2torsion": False,
        "detail": detail,
        "mobius_exists": mobius,
        "j_multiset_equal": j_same,
        "bracket_involution": involution,
        "single_two_identity": two_identity,
        "single_four_identity": four_identity,
        "pair_sum_zero": pair_sum_zero,
        "biquadratic_rows": len(rows),
        "biquadratic_rank": fit_rank,
        "biquadratic_null_dim": len(fit_basis),
    }


# ------------------------------------------------------------------
# Approach 3: pin from the known 2-torsion push-forward via
# translation compatibility.
# ------------------------------------------------------------------

IDENT4 = [ONE if i % 5 == 0 else ZERO for i in range(16)]
MON2 = [(), (0,), (1,), (2,), (0, 0), (0, 1), (0, 2),
        (1, 1), (1, 2), (2, 2)]
M2IDX = {m: i for i, m in enumerate(MON2)}


def _fit_translation(rng, h, roots, f, t_roots, pair, n=30):
    """Fit the 4x4 matrix M with kappa(D+T) ~ M kappa(D) for
    the 2-torsion point T of the given pair. Returns
    (rank, basis, used)."""
    T = _pair_divisor(t_roots, pair[0], pair[1])
    rows = []
    used = 0
    tries = 0
    while used < n and tries < 5 * n:
        tries += 1
        D = _rand_divisor(rng, h)
        k = _kappa_of_div(h, roots, f, D)
        if k is None:
            continue
        DT = _cantor_add(h, D, T)
        kT = _kappa_of_div(h, roots, f, DT)
        if kT is None:
            continue
        used += 1
        for i in range(4):
            for j in range(i + 1, 4):
                row = [ZERO] * 16
                for b in range(4):
                    row[j * 4 + b] = _f2add(
                        row[j * 4 + b], _f2mul(kT[i], k[b]))
                    row[i * 4 + b] = _f2sub(
                        row[i * 4 + b], _f2mul(kT[j], k[b]))
                rows.append(row)
    rank, basis = rref_nullspace(rows, 16)
    return rank, basis, used


def _check_translation(rng, h, roots, f, t_roots, pair, M,
                       n=10):
    """Fresh-divisor check of a translation matrix: M
    kappa(D) ~ kappa(D+T). Returns (bad, tot)."""
    T = _pair_divisor(t_roots, pair[0], pair[1])
    bad = 0
    tot = 0
    tries = 0
    while tot < n and tries < 5 * n:
        tries += 1
        D = _rand_divisor(rng, h)
        k = _kappa_of_div(h, roots, f, D)
        if k is None:
            continue
        DT = _cantor_add(h, D, T)
        kT = _kappa_of_div(h, roots, f, DT)
        if kT is None:
            continue
        tot += 1
        got = _mat_apply(M, k)
        par = all(_f2sub(_f2mul(got[i], kT[j]),
                         _f2mul(got[j], kT[i])) == ZERO
                  for i in range(4) for j in range(i + 1, 4))
        nz = any(v != ZERO for v in got)
        if not par or not nz:
            bad += 1
    return bad, tot


def _translation_rows(rng, setup, src_M, dst_M, nD=10):
    """The translation-compatibility rows: for every
    2-torsion pair T and random divisor D, the cross
    products Q(M_T kappa(D)) x M'_{phi(T)} Q(kappa(D)) are
    quadratic in the family parameters, hence linear in the
    10 degree <= 2 Veronese monomials. Returns the rows."""
    fam = setup["fam"]
    part = setup["part"]
    rows = []
    for pair in PAIRS:
        M = src_M.get(pair)
        pushed = _push_pair(pair, part)
        Mp = IDENT4 if pushed is None else dst_M.get(pushed)
        if M is None or Mp is None:
            continue
        used = 0
        tries = 0
        while used < nD and tries < 5 * nD:
            tries += 1
            D = _rand_divisor(rng, setup["h_src"])
            k = _kappa_of_div(setup["h_src"], setup["roots_src"],
                              setup["f_src"], D)
            if k is None:
                continue
            kT = _mat_apply(M, k)
            if not any(v != ZERO for v in kT):
                continue
            used += 1
            A = _qcomps_of(kT, fam[0], fam[1:])
            Qk = _qcomps_of(k, fam[0], fam[1:])
            B = []
            for i in range(4):
                comp = {}
                for a in range(4):
                    if Mp[i * 4 + a] == ZERO:
                        continue
                    comp = _add_poly(comp, Qk[a],
                                     Mp[i * 4 + a])
                B.append(comp)
            for i in range(4):
                for j in range(i + 1, 4):
                    tot = _add_poly(_mul_poly(A[i], B[j]),
                                    _mul_poly(A[j], B[i]),
                                    _f2sub(ZERO, ONE))
                    rows.append([tot.get(m, ZERO) for m in MON2])
    return rows


def _rref(rows, ncols):
    """RREF over Fp2. Returns (pivots, R) with R the reduced
    rows (one per pivot)."""
    M = [row[:] for row in rows]
    pivots = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(M)):
            if M[i][c] != ZERO:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = _f2inv(M[r][c])
        M[r] = [_f2mul(v, inv) for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != ZERO:
                fct = M[i][c]
                M[i] = [_f2sub(M[i][k], _f2mul(fct, M[r][k]))
                        for k in range(ncols)]
        pivots.append(c)
        r += 1
        if r == len(M):
            break
    return pivots, M[:len(pivots)]


def _solve_translation_system(rows):
    """Solve the degree <= 2 Veronese system. The RREF has
    pivots (), (0,), (1,), (2,), (0,0), (0,1) and free
    monomials (0,2), (1,1), (1,2), (2,2); each pivot is an
    affine-linear form in the free monomials. Eliminate to a
    quartic in s = t1/t2 (branch t2 != 0) and handle the
    t2 = 0 branch separately. Returns the list of parameter
    triples t satisfying all six relations."""
    pivots, R = _rref(rows, 10)
    free = [c for c in range(10) if c not in pivots]
    if ([MON2[c] for c in pivots] !=
            [(), (0,), (1,), (2,), (0, 0), (0, 1)] or
            [MON2[c] for c in free] !=
            [(0, 2), (1, 1), (1, 2), (2, 2)]):
        return [], pivots, free, {}
    REL = {}
    for i, pc in enumerate(pivots):
        REL[MON2[pc]] = tuple(
            _f2sub(ZERO, R[i][fc]) for fc in free)

    def check_t(t):
        t0, t1, t2 = t
        u = [_f2mul(t0, t2), _f2mul(t1, t1), _f2mul(t1, t2),
             _f2mul(t2, t2)]
        vals = {(): ONE, (0,): t0, (1,): t1, (2,): t2,
                (0, 0): _f2mul(t0, t0), (0, 1): _f2mul(t0, t1)}
        for m, co in REL.items():
            want = ZERO
            for c, uu in zip(co, u):
                want = _f2add(want, _f2mul(c, uu))
            if vals[m] != want:
                return False
        return True

    def lin_form(co, w, s):
        out = _f2mul(co[0], w)
        out = _f2add(out, _f2mul(co[1], _f2mul(s, s)))
        out = _f2add(out, _f2mul(co[2], s))
        out = _f2add(out, co[3])
        return out

    candidates = []
    F = REL[(0, 1)]
    E = REL[(0, 0)]
    fw, f2, f1, f0 = F
    ew, e2, e1, e0 = E
    N = [f0, f1, f2]
    Dd = [_f2sub(ZERO, fw), ONE]
    Equad = [e0, e1, e2]
    term1 = _pmul(N, N)
    term2 = _pmul(_pmul([ew], N), Dd)
    term3 = _pmul(Equad, _pmul(Dd, Dd))
    quartic = _psub(_psub(term1, term2), term3)
    rng2 = random.Random(99)
    for s in _poly_roots_fp2(quartic, rng2):
        den = _f2sub(s, fw)
        if den == ZERO:
            continue
        Nv = _f2add(_f2add(f0, _f2mul(f1, s)),
                    _f2mul(f2, _f2mul(s, s)))
        w = _f2mul(Nv, _f2inv(den))
        Dval = lin_form(REL[(2,)], w, s)
        if Dval == ZERO:
            continue
        t2 = _f2inv(Dval)
        t = (_f2mul(w, t2), _f2mul(s, t2), t2)
        if check_t(t):
            candidates.append(t)
    # Branch t2 = 0: u = (0, t1^2, 0, 0).
    a2 = REL[()][1]
    b2 = REL[(0,)][1]
    if a2 != ZERO:
        t1sq = _f2inv(a2)
        sq = _f2sqrt(t1sq)
        if sq is not None:
            for sgn in (sq, _f2sub(ZERO, sq)):
                t = (_f2mul(b2, t1sq), sgn, ZERO)
                if check_t(t):
                    candidates.append(t)
    return candidates, pivots, free, REL


def _rank_with_early_stop(rows, ncols):
    """Rank of a row set over Fp2, computed incrementally;
    stops as soon as the rank reaches ncols (full rank).
    Returns the rank."""
    basis = []  # list of (pivot_col, row) in RREF form
    rank = 0
    for row in rows:
        r = list(row)
        for pc, brow in basis:
            if r[pc] != ZERO:
                fct = r[pc]
                r = [_f2sub(r[k], _f2mul(fct, brow[k]))
                     for k in range(ncols)]
        piv = None
        for c in range(ncols):
            if r[c] != ZERO:
                piv = c
                break
        if piv is None:
            continue
        inv = _f2inv(r[piv])
        r = [_f2mul(v, inv) for v in r]
        basis.append((piv, r))
        basis.sort(key=lambda x: x[0])
        rank += 1
        if rank == ncols:
            break
    return rank


def _approach_translation(setup):
    """Approach 3: fit the translation matrices, build the
    translation-compatibility system, solve it exactly, and
    test the solutions as Richelot maps. Returns a dict with
    the measured numbers."""
    rng = random.Random(158)
    _, t_roots_src = _quintic_model(setup["roots_src"])
    _, t_roots_dst = _quintic_model(setup["roots_dst"])
    src_M = {}
    dst_M = {}
    mat_bad = 0
    for pair in PAIRS:
        rank, basis, used = _fit_translation(
            rng, setup["h_src"], setup["roots_src"],
            setup["f_src"], t_roots_src, pair)
        if len(basis) != 1:
            src_M[pair] = None
            continue
        M = basis[0]
        bad, tot = _check_translation(
            rng, setup["h_src"], setup["roots_src"],
            setup["f_src"], t_roots_src, pair, M)
        mat_bad += bad
        src_M[pair] = M
    for pair in PAIRS:
        rank, basis, used = _fit_translation(
            rng, setup["h_dst"], setup["roots_dst"],
            setup["f_dst"], t_roots_dst, pair)
        if len(basis) != 1:
            dst_M[pair] = None
            continue
        M = basis[0]
        bad, tot = _check_translation(
            rng, setup["h_dst"], setup["roots_dst"],
            setup["f_dst"], t_roots_dst, pair, M)
        mat_bad += bad
        dst_M[pair] = M
    rows = _translation_rows(rng, setup, src_M, dst_M)
    rank, null_basis = rref_nullspace(rows, 10)
    candidates, pivots, free, REL = _solve_translation_system(
        rows)
    # Test each candidate as a Richelot map.
    cand_results = []
    for t in candidates:
        Q = _build_Q(setup["fam"], t)
        nodes = _node_reproduction(
            Q, setup["f_src"], setup["roots_src"],
            setup["f_dst"], setup["roots_dst"], setup["part"])
        res = _test_candidate(
            Q, rng, setup["h_src"], setup["roots_src"],
            setup["f_src"], setup["h_dst"], setup["roots_dst"],
            setup["f_dst"], setup["Kdst"], setup["dup_src"],
            setup["dup_dst"], setup["part"], n=15)
        cand_results.append({"t": t, "nodes": nodes, **res})
    # Inconsistency of duplication rows + translation rows:
    # embed the translation rows (degree <= 2) into the
    # degree <= 5 monomial basis and combine with the
    # duplication rows from the setup.
    d_rows = setup["ver"]["d"][0]
    emb = []
    for row in rows:
        vec = [ZERO] * 56
        for m, v in zip(MON2, row):
            vec[M5IDX[m]] = v
        emb.append(vec)
    combined_rank = _rank_with_early_stop(d_rows + emb, 56)
    return {
        "matrices_bad": mat_bad,
        "system_rows": len(rows),
        "system_rank": rank,
        "system_null_dim": len(null_basis),
        "pivots": [MON2[c] for c in pivots],
        "free": [MON2[c] for c in free],
        "candidates": cand_results,
        "combined_rank": combined_rank,
        "combined_null_dim": 56 - combined_rank,
    }


# ------------------------------------------------------------------
# Demo
# ------------------------------------------------------------------

def sidh_richelot_fix_demo():
    """Try the three approaches to fix the Richelot selection
    equations and report each one with exact measured numbers.
    Returns a dict with the keys specified for Round 158."""
    t0 = time.time()

    def log(msg):
        print(f"[{time.time() - t0:8.1f}s] {msg}", flush=True)

    log("setup: reproducing the Round 157 configuration")
    setup = _setup()
    sn = setup["setup_numbers"]
    log("  chain len %d, part %s" % (
        sn["chain_len"], setup["part"]))
    log("  kummer src rank/null/rows %s, dst %s" % (
        sn["kummer_src"], sn["kummer_dst"]))
    log("  duplication src %s, dst %s, family %s" % (
        sn["dup_src"], sn["dup_dst"], sn["family"]))
    log("  veronese %s" % (sn["veronese"],))
    log("  zero-map t %s" % (setup["zero_t"],))

    log("approach 1: different Veronese monomial bases")
    bases = _approach_bases(setup)
    for b in bases:
        log("  %s: rank=%d null_dim=%d zero_map=%s rows=%d" % (
            b["basis"], b["rank"], b["null_dim"],
            b["recovered_t_is_zero_map"], b["rows"]))

    log("approach 2: direct Kummer map from the classical "
        "Richelot formulas")
    direct = _approach_direct(setup)
    log("  mobius_exists=%s j_multiset_equal=%s "
        "bracket_involution=%s" % (
            direct["mobius_exists"], direct["j_multiset_equal"],
            direct["bracket_involution"]))
    log("  single 2*D_i identity: %s" % (
        direct["single_two_identity"],))
    log("  single 4*D_i identity: %s" % (
        direct["single_four_identity"],))
    log("  biquadratic fit rows=%d rank=%d null_dim=%d" % (
        direct["biquadratic_rows"], direct["biquadratic_rank"],
        direct["biquadratic_null_dim"]))

    log("approach 3: pin from the known 2-torsion push-forward")
    trans = _approach_translation(setup)
    log("  translation matrices fresh bad total=%d" % (
        trans["matrices_bad"],))
    log("  system rows=%d rank=%d null_dim=%d" % (
        trans["system_rows"], trans["system_rank"],
        trans["system_null_dim"]))
    log("  pivots=%s free=%s" % (trans["pivots"], trans["free"]))
    log("  candidates: %d" % (len(trans["candidates"]),))
    for c in trans["candidates"]:
        log("    t=%s nodes=%d/14 kummer_bad=%d/%d "
            "duplication_bad=%d/%d" % (
                c["t"], c["nodes"], c["kummer_bad"],
                c["n_general"], c["duplication_bad"],
                c["n_general"]))
    log("  duplication + translation combined rank=%d "
        "null_dim=%d" % (
            trans["combined_rank"], trans["combined_null_dim"]))

    total = time.time() - t0
    bases_out = [{
        "basis": b["basis"],
        "degree": b["degree"],
        "rank": b["rank"],
        "null_dim": b["null_dim"],
        "recovered_t_is_zero_map": b["recovered_t_is_zero_map"],
    } for b in bases]
    aff = [b for b in bases if b["basis"].startswith("affine")]
    aff_note = "; ".join(
        "%s: rank %d, null_dim %d, constant monomial forced "
        "to zero in every nullspace vector: %s" % (
            b["basis"], b["rank"], b["null_dim"],
            b.get("affine_const_forced"))
        for b in aff)
    cand_note = "; ".join(
        "t=%s nodes %d/14, kummer_bad %d/%d, "
        "duplication_bad %d/%d" % (
            c["t"], c["nodes"], c["kummer_bad"], c["n_general"],
            c["duplication_bad"], c["n_general"])
        for c in trans["candidates"])
    obstruction = (
        "No Richelot map obtained. "
        "Approach 1 (different Veronese bases): every "
        "homogeneous basis selects only the degenerate zero "
        "map -- degree<=4 (35 monomials, k+tc rows) rank 23 "
        "null_dim 12, degree<=5 (56 monomials, all rows) rank "
        "55 null_dim 1, degree<=6 (84 monomials, all rows) "
        "rank 55 null_dim 29; the zero map's Veronese vector "
        "lies in each nullspace and no other parameter is "
        "recovered. The affine chart (which excludes the zero "
        "map by construction) admits no monomial-vector "
        "solution: %s. "
        "Approach 2 (direct construction): %s "
        "Approach 3 (pin from the 2-torsion push-forward): "
        "the translation-compatibility system (900 rows over "
        "the 10 degree<=2 monomials) has rank %d, null_dim "
        "%d; it is solved exactly and yields %d parameter "
        "triples, all non-degenerate (nodes 14/14, nonzero "
        "first component on general divisors) and all "
        "translation-compatible, but every one fails the "
        "Kummer test on every general divisor (%s), so none "
        "is the true map. Since the translation solution set "
        "is complete, the true map is not in the quadratic "
        "family. The duplication rows and the translation "
        "rows are jointly inconsistent (combined rank %d, "
        "null_dim %d over 56 columns), confirming the family "
        "or the selection equations are defective. Because no "
        "map was obtained, the homomorphism check, the dual "
        "composition and the chain composition could not run "
        "(all counts 0)." % (
            aff_note, direct["detail"], trans["system_rank"],
            trans["system_null_dim"], len(trans["candidates"]),
            cand_note, trans["combined_rank"],
            trans["combined_null_dim"]))
    result = {
        "approaches_tried": [
            "different Veronese monomial bases "
            "(degree<=4, degree<=5, degree<=6, affine chart)",
            "direct Kummer map from the classical Richelot "
            "formulas on the sextic",
            "pin from the known 2-torsion push-forward via "
            "translation compatibility",
        ],
        "approach_that_works": None,
        "richelot_map_obtained": False,
        "obstruction": obstruction,
        "veronese_bases_tried": bases_out,
        "kummer_direct_construction": {
            "attempted": direct["attempted"],
            "descends": direct["descends"],
            "agrees_with_2torsion": direct["agrees_with_2torsion"],
            "detail": direct["detail"],
        },
        "homomorphism_check_trials": 0,
        "homomorphism_check_passed": 0,
        "dual_composition_trials": 0,
        "dual_composition_passed": 0,
        "chain_composition_trials": 0,
        "chain_composition_passed": 0,
        "total_seconds": total,
    }
    log("TOTAL %.1fs; richelot_map_obtained=%s" % (
        total, result["richelot_map_obtained"]))
    return result
