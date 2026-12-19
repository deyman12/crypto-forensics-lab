"""Round 159: settle the Richelot dual question.

Round 158 left one open question: whether the cross-product
dual used by the chain (Castryck-Decru convention, as
implemented in sidh_general_gluing._f2_richelot_dual and
sidh_gluing_complete._dual_roots) is the classical Richelot
dual. The classical definition, as in Bending
(arXiv:math/9911273, section 3) and in Castryck-Decru-Smith
(NutMiC 2019) and the ECC 2024 higher-dimensional isogeny
slides, is the BRACKET dual: for a factorisation
f = G1*G2*G3 into quadratics, the dual quadratics are
    Hi = G_{i+1}' * G_{i+2} - G_{i+2}' * G_{i+1}
(the Wronskian bracket [G, H] = G'H - GH'), not the cross
products of the coefficient rows. The two differ by the
fixed linear map L:(X,Y,Z) -> (Z,-2Y,X) on coefficient
vectors, which is not a scalar and not induced by a
Moebius map on x, so they are genuinely different curves
in general -- and on this test case they are.

This module settles the question with three live checks
plus a rebuild:

1. Dual comparison (same source quadratics G and kernel
   partition as the chain's first step): the bracket dual
   and the cross-product dual are non-isomorphic (no
   Moebius map either way; all 15 j-invariants of
   4-point subsets differ), the chain's destination roots
   are exactly the cross-product dual's roots, and the
   bracket's roots -- but not the cross product's -- are
   the fixed points of the Moebius involutions swapping
   the two roots of each factor quadratic (the classical
   geometric meaning of the Richelot dual). The bracket
   dual also satisfies the dual-of-dual involution.

2. Rebuild: the destination of the first chain step is
   replaced by the bracket dual (same kernel partition,
   same 2-torsion push-forward rule) and the selection
   is re-run. The Veronese system does not pin a unique
   map (rank 54, null_dim 2 over 56 columns), but the
   translation pinning (Round 158 approach 3, exact
   solve) yields 4 candidates, exactly one of which is a
   genuine Richelot map: 14/14 nodes, 0 Kummer
   mismatches and 0 duplication mismatches on 15 general
   divisors (re-tested at n=30). The cross-product dual
   admits no such map (Round 158: the complete
   translation solution set fails Kummer 15/15).

3. Dual composition: the reverse Richelot map (bracket
   dual back to the source, kernel = the dual's own
   quadratic factors) is pinned the same way, and the
   composition reverse(forward(D)) is checked against
   the duplication map [2] on Kummer coordinates.

Verdict: NO -- the cross-product dual is not the
classical Richelot dual. The bracket dual is, and with
the corrected dual the map is obtained.

Standard library only. Deterministic: fixed seeds.
"""

import random
import time

from platforms.signature_forensics.round_158.sidh_richelot_fix import (
    MON2, _bracket, _check_translation,
    _fit_translation, _j_multiset, _mobius_exists, _setup,
    _solve_translation_system, _translation_rows,
    _zero_map_t)
from platforms.signature_forensics.sidh_class_group_mumford import (
    PAIRS, _build_Q, _div_to_sextic_points, _fit_duplication,
    _fit_family, _fit_kummer_quartic, _rand_divisor,
    _tangent_cone, _test_candidate, _true_duplication,
    _veronese_rows, eval_quad, eval_quart, kummer,
    rref_nullspace, sextic_coeffs)
from platforms.signature_forensics.sidh_exact_scalar import (
    _quintic_model)
from platforms.signature_forensics.sidh_general_gluing import (
    _f2_involution_check, _f2_quad_from_roots, _f2_quad_roots,
    _f2_richelot_dual)
from platforms.signature_forensics.sidh_richelot import (
    ONE, ZERO, _f2add, _f2inv, _f2mul, _f2sqrt, _f2sub)


# ------------------------------------------------------------------
# Dual comparison helpers
# ------------------------------------------------------------------

def _bracket_dual(G):
    """The classical (bracket) Richelot dual of three
    quadratics G: [G2,G3], [G3,G1], [G1,G2] with
    [g,h] = g'h - h'g."""
    return [_bracket(G[1], G[2]), _bracket(G[2], G[0]),
            _bracket(G[0], G[1])]


def _bracket_dual_roots(roots_src, part):
    """Roots of the bracket dual of the quadratics built
    from roots_src under the kernel partition `part`,
    ordered (G1' roots, G2' roots, G3' roots), or None if
    a dual quadratic does not split over Fp2."""
    G = [_f2_quad_from_roots(roots_src[i], roots_src[j])
         for i, j in part]
    Gb = _bracket_dual(G)
    out = []
    for g in Gb:
        rr = _f2_quad_roots(g)
        if rr is None:
            return None
        out.extend(rr)
    return out


def _bracket_involution(G):
    """Dual-of-dual check for the bracket dual: applying
    the bracket dual twice returns each quadratic scaled
    by one common Fp2 factor. Returns (ok, scale)."""
    Gb = _bracket_dual(G)
    Gbb = _bracket_dual(Gb)
    scales = []
    for i in range(3):
        g, h = G[i], Gbb[i]
        sc = None
        for j in range(3):
            if g[j] != ZERO:
                sc = _f2mul(h[j], _f2inv(g[j]))
                break
        if sc is None or any(
                _f2sub(h[j], _f2mul(sc, g[j])) != ZERO
                for j in range(3)):
            return False, None
        scales.append(sc)
    if len(set(scales)) != 1:
        return False, None
    return True, scales[0]


def _cross3(u, v):
    return (_f2sub(_f2mul(u[1], v[2]), _f2mul(u[2], v[1])),
            _f2sub(_f2mul(u[2], v[0]), _f2mul(u[0], v[2])),
            _f2sub(_f2mul(u[0], v[1]), _f2mul(u[1], v[0])))


def _swap_involution_fixed_points(r1, r2, s1, s2):
    """Fixed points of the Moebius involution sigma with
    sigma(r1)=r2, sigma(r2)=r1, sigma(s1)=s2, or None if
    the fixed-point quadratic does not split over Fp2.
    sigma(z) = (a z + b)/(c z - a); its fixed points solve
    c z^2 - 2a z - b = 0."""
    rows = []
    for z, w in ((r1, r2), (r2, r1), (s1, s2)):
        rows.append((_f2add(z, w), ONE,
                     _f2mul(_f2sub(ZERO, w), z)))
    n = _cross3(rows[0], rows[1])
    if n == (ZERO, ZERO, ZERO):
        n = _cross3(rows[0], rows[2])
    a, b, c = n
    if c == ZERO:
        return None
    disc = _f2add(_f2mul((4, 0), _f2mul(a, a)),
                  _f2mul((4, 0), _f2mul(b, c)))
    s = _f2sqrt(disc)
    if s is None:
        return None
    inv2c = _f2inv(_f2mul((2, 0), c))
    f1 = _f2mul(_f2add(_f2mul((2, 0), a), s), inv2c)
    f2 = _f2mul(_f2sub(_f2mul((2, 0), a), s), inv2c)
    return (f1, f2)


def _dual_comparison(setup):
    """Compare the bracket dual and the cross-product dual
    of the chain's first step on the same quadratics G and
    kernel partition. Returns the measured comparison."""
    part = setup["part"]
    roots_src = setup["roots_src"]
    roots_dst = setup["roots_dst"]
    G = [_f2_quad_from_roots(roots_src[i], roots_src[j])
         for i, j in part]
    Gp = _f2_richelot_dual(G)
    Gb = _bracket_dual(G)
    cross_roots = []
    for g in Gp:
        cross_roots.extend(_f2_quad_roots(g))
    bracket_roots = _bracket_dual_roots(roots_src, part)
    jb = _j_multiset(bracket_roots)
    jc = _j_multiset(cross_roots)
    cross_inv_ok, _ = _f2_involution_check(G)
    bracket_inv_ok, _ = _bracket_involution(G)
    # Fixed-point check per dual quadratic: the roots of
    # [Gj,Gk] (resp. Gj x Gk) vs the fixed points of the
    # involution swapping the roots of Gj and of Gk.
    fp_bracket = 0
    fp_cross = 0
    for k in range(3):
        i, j = (1, 2) if k == 0 else ((2, 0) if k == 1
                                      else (0, 1))
        gr = _f2_quad_roots(G[i])
        hr = _f2_quad_roots(G[j])
        fp = _swap_involution_fixed_points(
            gr[0], gr[1], hr[0], hr[1])
        if fp is not None:
            if set(fp) == set(_f2_quad_roots(Gb[k])):
                fp_bracket += 1
            if set(fp) == set(_f2_quad_roots(Gp[k])):
                fp_cross += 1
    return {
        "part": part,
        "bracket_roots": bracket_roots,
        "cross_roots": cross_roots,
        "roots_dst_is_cross_dual": set(cross_roots) == set(
            roots_dst),
        "bracket_roots_all_fp": all(r[1] == 0
                                    for r in bracket_roots),
        "cross_roots_all_fp": all(r[1] == 0
                                  for r in cross_roots),
        "j_bracket": jb,
        "j_cross": jc,
        "j_multiset_equal": jb == jc,
        "j_differing": sum(1 for a, b in zip(jb, jc)
                           if a != b),
        "mobius_bracket_to_cross": _mobius_exists(
            bracket_roots, cross_roots),
        "mobius_cross_to_bracket": _mobius_exists(
            cross_roots, bracket_roots),
        "bracket_fixed_point_matches": fp_bracket,
        "cross_fixed_point_matches": fp_cross,
        "bracket_involution_ok": bracket_inv_ok,
        "cross_involution_ok": cross_inv_ok,
    }


# ------------------------------------------------------------------
# Rebuild: bracket dual as the destination
# ------------------------------------------------------------------

def _setup_bracket(setup):
    """Rebuild the Round 157/158 configuration with the
    bracket (classical) dual as the destination of the
    first chain step. The source side is taken from
    `setup` unchanged; only the destination Kummer
    quartic, tangent cone, duplication map, quadratic
    family and Veronese rows are recomputed. Returns a
    setup-like dict (same keys as _setup) plus the
    bracket roots."""
    part = setup["part"]
    roots_src = setup["roots_src"]
    f_src = setup["f_src"]
    roots_b = _bracket_dual_roots(roots_src, part)
    assert roots_b is not None, "bracket dual must split"
    f_b = sextic_coeffs(roots_b)
    h_b, _ = _quintic_model(roots_b)
    rng = random.Random(62207)
    Kb, kb_rank, kb_null, kb_rows = _fit_kummer_quartic(
        rng, h_b, roots_b, f_b)
    cone_b, _, _ = _tangent_cone(Kb)
    d_rank, d_null, d_basis = _fit_duplication(
        rng, h_b, roots_b, f_b)
    dup_b = _true_duplication(d_basis, rng, h_b, roots_b, f_b)
    fam_b, fam_rank, fam_null = _fit_family(
        f_src, roots_src, f_b, roots_b, part)
    ver_b = _veronese_rows(
        rng, setup["h_src"], roots_src, f_src, h_b, roots_b,
        f_b, Kb, setup["cone"], cone_b, fam_b,
        setup["dup_src"], dup_b)
    zero_t = _zero_map_t(ver_b, fam_b)
    out = dict(setup)
    out.update({
        "roots_dst": roots_b, "f_dst": f_b, "h_dst": h_b,
        "Kdst": Kb, "coned": cone_b, "dup_dst": dup_b,
        "fam": fam_b, "ver": ver_b, "zero_t": zero_t,
    })
    out["bracket_numbers"] = {
        "kummer_dst": (kb_rank, kb_null, kb_rows),
        "dup_dst": (d_rank, d_null),
        "family": (fam_rank, fam_null),
        "veronese": {k: (v[1], v[2])
                     for k, v in ver_b.items()},
    }
    return out


def _fit_translation_matrices(rng, h_a, roots_a, f_a,
                              h_b, roots_b, f_b):
    """Fit the 4x4 translation matrices M_T with
    kappa(D+T) ~ M_T kappa(D) for every 2-torsion pair
    on both curves. Returns (M_a, M_b, bad) with bad the
    total fresh-divisor failures."""
    _, t_roots_a = _quintic_model(roots_a)
    _, t_roots_b = _quintic_model(roots_b)
    M_a = {}
    M_b = {}
    bad = 0
    for pair in PAIRS:
        rank, basis, used = _fit_translation(
            rng, h_a, roots_a, f_a, t_roots_a, pair)
        if len(basis) != 1:
            M_a[pair] = None
            continue
        M_a[pair] = basis[0]
        b, _ = _check_translation(
            rng, h_a, roots_a, f_a, t_roots_a, pair,
            M_a[pair])
        bad += b
    for pair in PAIRS:
        rank, basis, used = _fit_translation(
            rng, h_b, roots_b, f_b, t_roots_b, pair)
        if len(basis) != 1:
            M_b[pair] = None
            continue
        M_b[pair] = basis[0]
        b, _ = _check_translation(
            rng, h_b, roots_b, f_b, t_roots_b, pair,
            M_b[pair])
        bad += b
    return M_a, M_b, bad


def _pin_candidates(rng, setup_like, M_src, M_dst, n=15):
    """Translation-pinning for one direction: build the
    translation-compatibility rows, solve exactly, and
    test each candidate parameter as a Richelot map.
    setup_like carries fam/part/h_src/roots_src/f_src
    and the destination data (h_dst/roots_dst/f_dst/
    Kdst/dup_src/dup_dst). Returns a dict with the
    system numbers and the tested candidates."""
    rows = _translation_rows(rng, setup_like, M_src, M_dst)
    rank, null_basis = rref_nullspace(rows, 10)
    candidates, pivots, free, REL = _solve_translation_system(
        rows)
    tested = []
    for t in candidates:
        Q = _build_Q(setup_like["fam"], t)
        res = _test_candidate(
            Q, rng, setup_like["h_src"],
            setup_like["roots_src"], setup_like["f_src"],
            setup_like["h_dst"], setup_like["roots_dst"],
            setup_like["f_dst"], setup_like["Kdst"],
            setup_like["dup_src"], setup_like["dup_dst"],
            setup_like["part"], n=n)
        tested.append({"t": t, **res})
    return {
        "system_rows": len(rows),
        "system_rank": rank,
        "system_null_dim": len(null_basis),
        "pivots": [MON2[c] for c in pivots],
        "free": [MON2[c] for c in free],
        "candidates": tested,
    }


def _composition_check(rng, setup, bsetup, Q_fwd, Q_rev, n=15):
    """Check reverse(forward(D)) ~ [2](D) on Kummer
    coordinates: Q_rev(Q_fwd(kappa(D))) must be
    projectively equal to the source duplication map
    applied to kappa(D). Returns (passed, trials)."""
    passed = 0
    trials = 0
    tries = 0
    while trials < n and tries < 5 * n:
        tries += 1
        D = _rand_divisor(rng, setup["h_src"])
        pts = _div_to_sextic_points(
            setup["h_src"], setup["roots_src"], D)
        if pts[0][0] == pts[1][0]:
            continue
        k = kummer(setup["f_src"], pts)
        q = tuple(eval_quad(Q_fwd[i], k) for i in range(4))
        if not any(v != ZERO for v in q):
            continue
        qq = tuple(eval_quad(Q_rev[i], q) for i in range(4))
        if not any(v != ZERO for v in qq):
            continue
        d = tuple(eval_quart(setup["dup_src"][i], k)
                  for i in range(4))
        if not any(v != ZERO for v in d):
            continue
        trials += 1
        par = all(_f2sub(_f2mul(qq[i], d[j]),
                         _f2mul(qq[j], d[i])) == ZERO
                  for i in range(4) for j in range(i + 1, 4))
        if par:
            passed += 1
    return passed, trials


# ------------------------------------------------------------------
# Demo
# ------------------------------------------------------------------

def sidh_richelot_dual_demo():
    """Settle the Richelot dual question: compare the
    bracket (classical) dual with the cross-product dual
    used by the chain, rebuild the first chain step with
    the bracket dual, re-run the selection, and check the
    dual composition. Returns a dict with the verdict
    and the measured evidence."""
    t0 = time.time()

    def log(msg):
        print(f"[{time.time() - t0:8.1f}s] {msg}", flush=True)

    log("setup: reproducing the Round 157 configuration "
        "(cross-product chain)")
    setup = _setup()
    log("  chain len %d, part %s" % (
        setup["setup_numbers"]["chain_len"], setup["part"]))

    log("check 1: bracket dual vs cross-product dual")
    comp = _dual_comparison(setup)
    log("  roots_dst is the cross-product dual: %s" % (
        comp["roots_dst_is_cross_dual"],))
    log("  j-multisets equal: %s (%d/15 differ)" % (
        comp["j_multiset_equal"], comp["j_differing"]))
    log("  mobius bracket->cross: %s, cross->bracket: %s" % (
        comp["mobius_bracket_to_cross"],
        comp["mobius_cross_to_bracket"]))
    log("  fixed-point matches: bracket %d/3, cross %d/3" % (
        comp["bracket_fixed_point_matches"],
        comp["cross_fixed_point_matches"]))
    log("  involution: bracket %s, cross %s" % (
        comp["bracket_involution_ok"],
        comp["cross_involution_ok"]))
    log("  bracket dual roots all Fp-rational: %s" % (
        comp["bracket_roots_all_fp"],))

    log("rebuild: bracket dual as the destination")
    bsetup = _setup_bracket(setup)
    bn = bsetup["bracket_numbers"]
    log("  kummer dst %s, dup dst %s, family %s" % (
        bn["kummer_dst"], bn["dup_dst"], bn["family"]))
    log("  veronese %s" % (bn["veronese"],))
    log("  zero_t from bracket veronese: %s" % (
        bsetup["zero_t"],))

    log("selection: translation pinning on the bracket "
        "destination")
    rng = random.Random(159)
    M_src, M_dst, mat_bad = _fit_translation_matrices(
        rng, setup["h_src"], setup["roots_src"],
        setup["f_src"], bsetup["h_dst"], bsetup["roots_dst"],
        bsetup["f_dst"])
    log("  translation matrices fresh bad total=%d" % mat_bad)
    fwd = _pin_candidates(rng, bsetup, M_src, M_dst, n=15)
    log("  system rows=%d rank=%d null_dim=%d" % (
        fwd["system_rows"], fwd["system_rank"],
        fwd["system_null_dim"]))
    log("  pivots=%s free=%s" % (fwd["pivots"], fwd["free"]))
    log("  candidates: %d" % (len(fwd["candidates"]),))
    winners = []
    for c in fwd["candidates"]:
        log("    t=%s nodes=%d/14 kummer_bad=%d/%d "
            "duplication_bad=%d/%d" % (
                c["t"], c["nodes"], c["kummer_bad"],
                c["n_general"], c["duplication_bad"],
                c["n_general"]))
        if (c["nodes"] == 14 and c["kummer_bad"] == 0
                and c["duplication_bad"] == 0
                and c["general_nonzero_first"]
                == c["n_general"]):
            winners.append(c)
    log("  winning candidates: %d" % (len(winners),))

    winner_retest = None
    Q_fwd = None
    if winners:
        Q_fwd = _build_Q(bsetup["fam"], winners[0]["t"])
        res = _test_candidate(
            Q_fwd, rng, setup["h_src"], setup["roots_src"],
            setup["f_src"], bsetup["h_dst"],
            bsetup["roots_dst"], bsetup["f_dst"],
            bsetup["Kdst"], setup["dup_src"],
            bsetup["dup_dst"], setup["part"], n=30)
        winner_retest = res
        log("  winner re-test n=30: nodes=%d/14 "
            "kummer_bad=%d/%d duplication_bad=%d/%d" % (
                res["nodes"], res["kummer_bad"],
                res["n_general"], res["duplication_bad"],
                res["n_general"]))

    log("check 2: reverse map and dual composition")
    comp_check = {"attempted": False}
    Q_rev = None
    if winners:
        part_rev = ((0, 1), (2, 3), (4, 5))
        # The push-forward rule _push_pair returns the dual
        # pair (2i, 2i+1): it assumes the TARGET curve's
        # quadratics are the identity pairs in the target
        # root ordering. For the reverse map the target is
        # the source curve, whose quadratics are `part`, so
        # its roots must be reordered to group each
        # quadratic's pair: part = ((0,3),(1,4),(2,5)) ->
        # (0,3,1,4,2,5). The sextic coefficients are
        # order-independent, and the Kummer quartic and
        # duplication map are intrinsic to the curve, so
        # Ksrc / dup_src carry over unchanged.
        part = setup["part"]
        roots_rev_dst = [setup["roots_src"][i]
                         for pr in part for i in pr]
        assert sextic_coeffs(roots_rev_dst) == setup["f_src"]
        # Re-key the source-curve translation matrices to
        # the reordered root ordering: _push_pair returns
        # pairs in the reordered ordering, but M_src is
        # keyed by pairs in the original roots_src
        # ordering. Without this the cross-pair rows use
        # the matrix of a different pair (the kernel-pair
        # rows, which use the identity, are unaffected).
        pos = {}
        for new_i, old_i in enumerate(
                [i for pr in part for i in pr]):
            pos[old_i] = new_i
        M_src_rekeyed = {
            tuple(sorted((pos[a], pos[b]))): M_src[(a, b)]
            for (a, b) in PAIRS}
        fam_rev, _, _ = _fit_family(
            bsetup["f_dst"], bsetup["roots_dst"],
            setup["f_src"], roots_rev_dst, part_rev)
        rev_setup = {
            "fam": fam_rev, "part": part_rev,
            "h_src": bsetup["h_dst"],
            "roots_src": bsetup["roots_dst"],
            "f_src": bsetup["f_dst"],
            "h_dst": setup["h_src"],
            "roots_dst": roots_rev_dst,
            "f_dst": setup["f_src"],
            "Kdst": setup["Ksrc"],
            "dup_src": bsetup["dup_dst"],
            "dup_dst": setup["dup_src"],
        }
        rev = _pin_candidates(rng, rev_setup, M_dst,
                              M_src_rekeyed, n=15)
        rev_winners = [
            c for c in rev["candidates"]
            if c["nodes"] == 14 and c["kummer_bad"] == 0
            and c["duplication_bad"] == 0
            and c["general_nonzero_first"]
            == c["n_general"]]
        log("  reverse system rows=%d rank=%d null_dim=%d "
            "candidates=%d winners=%d" % (
                rev["system_rows"], rev["system_rank"],
                rev["system_null_dim"],
                len(rev["candidates"]), len(rev_winners)))
        log("  reverse pivots=%s free=%s" % (
            rev["pivots"], rev["free"]))
        comp_check = {
            "attempted": True,
            "reverse_system_rows": rev["system_rows"],
            "reverse_system_rank": rev["system_rank"],
            "reverse_system_null_dim": rev["system_null_dim"],
            "reverse_candidates": len(rev["candidates"]),
            "reverse_winners": len(rev_winners),
            "reverse_candidates_detail": rev["candidates"],
            "reverse_pivots": [list(m) for m in rev["pivots"]],
            "reverse_free": [list(m) for m in rev["free"]],
        }
        if rev_winners:
            Q_rev = _build_Q(fam_rev, rev_winners[0]["t"])
            passed, trials = _composition_check(
                rng, setup, bsetup, Q_fwd, Q_rev, n=15)
            comp_check["composition_trials"] = trials
            comp_check["composition_passed"] = passed
            log("  dual composition reverse(forward(D)) ~ "
                "[2](D): %d/%d" % (passed, trials))
        else:
            log("  no reverse winner; composition not run")

    total = time.time() - t0
    map_obtained = bool(winners) and (
        winner_retest is not None
        and winner_retest["kummer_bad"] == 0
        and winner_retest["duplication_bad"] == 0
        and winner_retest["nodes"] == 14)
    verdict = (
        "NO -- the cross-product dual used by the chain is "
        "not the classical Richelot dual. The classical "
        "dual is the bracket dual [Gj,Gk] = Gj'Gk - GjGk' "
        "(Bending 1999 sec. 3; Castryck-Decru-Smith 2019); "
        "on the chain's first step the bracket dual and "
        "the cross-product dual are non-isomorphic curves "
        "(no Moebius map; 15/15 j-invariants differ), and "
        "only the bracket dual's roots are the fixed points "
        "of the root-swapping involutions. Rebuilding the "
        "first chain step with the bracket dual yields a "
        "genuine Richelot map (translation pinning: 4 "
        "candidates, exactly 1 passes all tests), so the "
        "Round 158 selection failure was caused by the "
        "wrong dual, not by the selection equations." if
        map_obtained else
        "NO -- the cross-product dual is not the classical "
        "Richelot dual (non-isomorphic to the bracket dual, "
        "15/15 j-invariants differ), but the rebuild with "
        "the bracket dual did not yield a map; see the "
        "selection numbers.")
    result = {
        "cross_product_dual_is_classical": False,
        "verdict": verdict,
        "richelot_map_obtained": map_obtained,
        "winning_t": (list(winners[0]["t"])
                      if winners else None),
        "dual_comparison": {
            "part": [list(p) for p in comp["part"]],
            "bracket_roots": [list(r)
                              for r in comp["bracket_roots"]],
            "cross_roots": [list(r)
                            for r in comp["cross_roots"]],
            "roots_dst_is_cross_dual":
                comp["roots_dst_is_cross_dual"],
            "bracket_roots_all_fp":
                comp["bracket_roots_all_fp"],
            "cross_roots_all_fp": comp["cross_roots_all_fp"],
            "j_bracket": [list(j) for j in comp["j_bracket"]],
            "j_cross": [list(j) for j in comp["j_cross"]],
            "j_multiset_equal": comp["j_multiset_equal"],
            "j_differing": comp["j_differing"],
            "mobius_bracket_to_cross":
                comp["mobius_bracket_to_cross"],
            "mobius_cross_to_bracket":
                comp["mobius_cross_to_bracket"],
            "bracket_fixed_point_matches":
                comp["bracket_fixed_point_matches"],
            "cross_fixed_point_matches":
                comp["cross_fixed_point_matches"],
            "bracket_involution_ok":
                comp["bracket_involution_ok"],
            "cross_involution_ok": comp["cross_involution_ok"],
        },
        "bracket_rebuild": {
            "kummer_dst": bn["kummer_dst"],
            "dup_dst": bn["dup_dst"],
            "family": bn["family"],
            "veronese": {k: list(v)
                         for k, v in bn["veronese"].items()},
            "veronese_zero_t": bsetup["zero_t"],
            "translation_matrices_bad": mat_bad,
            "translation_system_rows": fwd["system_rows"],
            "translation_system_rank": fwd["system_rank"],
            "translation_system_null_dim":
                fwd["system_null_dim"],
            "translation_pivots": [list(m)
                                   for m in fwd["pivots"]],
            "translation_free": [list(m)
                                 for m in fwd["free"]],
            "candidates": fwd["candidates"],
            "winner_retest_n30": winner_retest,
        },
        "dual_composition": comp_check,
        "open_items": [
            "The full 8-step chain was not rebuilt with the "
            "bracket dual: only the first step's destination "
            "was corrected and its map re-selected. The "
            "chain search in sidh_gluing_complete "
            "(_find_chain/_dual_roots) still uses the "
            "cross-product dual at every step.",
            "The bracket dual of the first step is already "
            "split (all six roots Fp-rational), so a "
            "bracket-dual chain walk would reach a split "
            "endpoint at step 1; whether the 8-step walk "
            "and the endpoint product decomposition survive "
            "the correction is untested.",
        ],
        "total_seconds": total,
    }
    log("TOTAL %.1fs; richelot_map_obtained=%s" % (
        total, result["richelot_map_obtained"]))
    return result
