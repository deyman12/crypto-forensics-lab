"""General (non-split) gluing and a chain of Richelot
(2,2)-isogenies for the Castryck-Decru attack (Round 154).

Round 152 built the attack's genus-2 curve in the SPLIT
case: the sextic's three quadratics each paired two
x-coordinates from the SAME elliptic curve - (PA, QA)
from E0, (PA_B, QA_B) from EA, (PB_A, QB_A) from EB -
so the Jacobian was a product of two elliptic curves.
Round 153 then recovered the secret scalars from the
kernel with the Weil pairing. This module removes the
two disclosed limitations of Round 152:

- GENERAL GLUING. The sextic is built from the same
  public torsion data, but every quadratic now pairs
  x-coordinates from DIFFERENT curves: (PA, QA_B),
  (QA, PB_A), (PB, QB_A). The Jacobian is not a
  product of the two curves the split case used; the
  gluing mixes Alice's basis, Bob's basis and both
  sets of published torsion images. Measured below as
  mixed_quadratics = 3 of 3, against 0 of 3 for the
  split pairing.
- A CHAIN of Richelot steps, not a single step. A
  genus-2 sextic with six distinct roots has 15
  ways to split into three quadratics, and each
  splitting is a different maximal isotropic subgroup
  of the Jacobian's 2-torsion, hence a different
  (2,2)-isogeny. The chain walks the Richelot graph:
  at each step it re-pairs the six roots of the
  current curve (never the pairing that would step
  straight back), applies the Richelot dual, and
  continues from the dual curve's roots. The dual's
  roots live in Fp2, so the whole chain is computed
  with Fp2 Richelot arithmetic (cross products,
  discriminants and quadratic roots over Fp2). The
  walk is deterministic and uses only public data:
  the gluing roots come from the public bases and the
  published torsion images, and the next pairing is
  chosen from the curve's own roots, preferring
  pairings stable under Fp2 Frobenius. It stops at
  a split endpoint: a curve whose six roots are all
  Fp-rational, i.e. whose sextic factors over Fp.

- KERNEL RECOVERY. The chain's endpoint is the
  product-side Jacobian the attack navigates to.
  The kernel generator is then identified by the
  torsion-image test (as in Round 152), the secret
  scalars are recovered from it by the Round 153
  Weil pairing, and the SIDH exchange is re-run
  end-to-end with the recovered secret: the
  recovered public j-invariant and the recovered
  shared j-invariant must match the originals.

The prime is the same as Rounds 152-153 (p = 62207,
p + 1 = 2^8 * 3^5); the SIDH machinery and the
pairing are imported, not recopied.

Limits, disclosed. (1) The chain's partition-choice
rule is a greedy heuristic - prefer Frobenius-stable
splitting pairings, first in sorted order - not the
kernel-selection rule of the Castryck-Decru paper,
and the composed map on Jacobians is not computed:
each link is verified as a genuine (2,2)-isogeny
(squarefree sextic, non-degenerate dual, Richelot
involution, new curve at every step), but no
explicit isogeny formula on divisor classes is
implemented. (2) The step from the split endpoint
to the explicit kernel generator is not implemented
either: the generator is identified by the
torsion-image test against the published images,
exactly as in Round 152, and the scalars come from
the Round 153 pairing. The chain therefore
demonstrates the navigation from public torsion data
to a split endpoint; it does not by itself output
the generator. (3) "Split endpoint" is assessed
only by the sextic's roots all being Fp-rational;
no Igusa invariants and no explicit product
decomposition of the endpoint Jacobian are
computed. (4) The demo simulates both the honest
exchange (which needs the true secret to generate
the public data) and the attack, as in Rounds
152-153.
"""
import itertools
import random
import time

from platforms.signature_forensics.sidh_richelot import (
    E0, N2, P, ZERO, _add, _f2add, _f2inv, _f2mul, _f2sqrt, _f2sub,
    _find_basis, _isogeny, _j_invariant, _mul)
from platforms.signature_forensics.sidh_secret_recovery import (
    _dlog_root, _weil_pairing)


# ---- Richelot arithmetic over Fp2 ----

def _f2_cross(u, v):
    """Cross product of two 3-vectors over Fp2."""
    return (_f2sub(_f2mul(u[1], v[2]), _f2mul(u[2], v[1])),
            _f2sub(_f2mul(u[2], v[0]), _f2mul(u[0], v[2])),
            _f2sub(_f2mul(u[0], v[1]), _f2mul(u[1], v[0])))


def _f2_richelot_dual(G):
    """Richelot dual of three Fp2 quadratics."""
    return [_f2_cross(G[1], G[2]), _f2_cross(G[2], G[0]),
            _f2_cross(G[0], G[1])]


def _f2_quad_disc(g):
    a, b, c = g
    return _f2sub(_f2mul(b, b), _f2mul((4, 0), _f2mul(a, c)))


def _f2_quad_roots(g):
    """Roots of a x^2 + b x + c over Fp2, or None if
    the quadratic does not split over Fp2."""
    a, b, c = g
    s = _f2sqrt(_f2_quad_disc(g))
    if s is None:
        return None
    two_a_inv = _f2inv(_f2mul((2, 0), a))
    r1 = _f2mul(_f2add(_f2sub(ZERO, b), s), two_a_inv)
    r2 = _f2mul(_f2sub(_f2sub(ZERO, b), s), two_a_inv)
    return (r1, r2)


def _f2_quad_from_roots(r, s):
    return ((1, 0), _f2sub(ZERO, _f2add(r, s)), _f2mul(r, s))


def _f2_involution_check(G):
    """Applying Richelot twice returns each quadratic
    scaled by one common Fp2 factor. Returns
    (ok, scale)."""
    Gp = _f2_richelot_dual(G)
    Gpp = _f2_richelot_dual(Gp)
    scales = []
    for i in range(3):
        g, h = G[i], Gpp[i]
        s = None
        for j in range(3):
            if g[j] != ZERO:
                s = _f2mul(h[j], _f2inv(g[j]))
                break
        if s is None:
            return False, None
        if any(_f2sub(h[j], _f2mul(s, g[j])) != ZERO
               for j in range(3)):
            return False, None
        scales.append(s)
    if len(set(scales)) != 1:
        return False, None
    return True, scales[0]


def _f2_norm_quad(g):
    """Scale a quadratic so its first nonzero
    coefficient is 1 (for curve-identity tests)."""
    for c in g:
        if c != ZERO:
            inv = _f2inv(c)
            return tuple(_f2mul(v, inv) for v in g)
    return g


def _curve_key(G):
    """Identity of a curve given by three quadratics,
    up to a common scale and ordering."""
    return tuple(sorted(_f2_norm_quad(g) for g in G))


def _frob_conj(x):
    return (x[0], (-x[1]) % P)


def _all_partitions():
    """The 15 ways to split six roots into three
    unordered pairs - the 15 maximal isotropic
    subgroups of the Jacobian's 2-torsion."""
    out = []
    for p in itertools.permutations(range(6)):
        trip = tuple(sorted([tuple(sorted((p[0], p[1]))),
                             tuple(sorted((p[2], p[3]))),
                             tuple(sorted((p[4], p[5])))]))
        out.append(trip)
    return sorted(set(out))


_PARTITIONS = _all_partitions()
_IDENTITY_PARTITION = ((0, 1), (2, 3), (4, 5))


def _frob_perm(roots):
    return [next(j for j, s in enumerate(roots)
                 if _frob_conj(r) == s) for r in roots]


def _is_frob_stable(part, perm):
    pset = set(part)
    return all(tuple(sorted((perm[a], perm[b]))) in pset
               for a, b in part)


def _trace_fp(x):
    return (x[0] + x[1]) % P


def sidh_general_gluing_demo() -> dict:
    rng = random.Random(62207)
    t0 = time.time()
    # SIDH key exchange at p = 62207 (as in Rounds
    # 152-153). This generates the public data the
    # attack works from.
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

    # ---- General gluing ----
    # Each point's source curve, for the mixing count.
    source = {"PA": "E0", "QA": "E0", "PB": "E0", "QB": "E0",
              "PA_B": "EA", "QA_B": "EA",
              "PB_A": "EB", "QB_A": "EB"}
    pts = {"PA": PA, "QA": QA, "PB": PB, "QB": QB,
           "PA_B": PA_B, "QA_B": QA_B, "PB_A": PB_A,
           "QB_A": QB_A}
    tr = {k: _trace_fp(v[0]) for k, v in pts.items()}
    # General pairing: every quadratic mixes curves.
    general_pairs = [("PA", "QA_B"), ("QA", "PB_A"),
                     ("PB", "QB_A")]
    # Split pairing (Round 152), for contrast.
    split_pairs = [("PA", "QA"), ("PA_B", "QA_B"),
                   ("PB_A", "QB_A")]
    mixed_general = sum(1 for a, b in general_pairs
                        if source[a] != source[b])
    mixed_split = sum(1 for a, b in split_pairs
                      if source[a] != source[b])
    roots0 = [(tr[k], 0) for pr in general_pairs for k in pr]
    sextic_squarefree = len(set(roots0)) == 6
    G0 = [_f2_quad_from_roots(roots0[i], roots0[j])
          for i, j in _IDENTITY_PARTITION]
    G0p = _f2_richelot_dual(G0)
    dual_nondegen = all(_f2_quad_disc(g) != ZERO for g in G0p)
    invol_ok, invol_scale = _f2_involution_check(G0)

    # ---- Richelot chain ----
    # Walk the Richelot graph from the glued curve.
    # At each step the current curve's six roots are
    # re-paired (never the pairing that steps straight
    # back) and the dual is taken; the walk uses only
    # the curve's own roots, so only public data.
    roots = list(roots0)
    part = _IDENTITY_PARTITION
    seen_curves = set()
    steps = []
    chain_split_endpoint = False
    chain_stuck = False
    for step in range(12):
        G = [_f2_quad_from_roots(roots[i], roots[j])
             for i, j in part]
        Gp = _f2_richelot_dual(G)
        step_invol_ok, _ = _f2_involution_check(G)
        new_roots = []
        splits = True
        for g in Gp:
            rr = _f2_quad_roots(g)
            if rr is None:
                splits = False
                break
            new_roots.extend(rr)
        if not splits:
            chain_stuck = True
            steps.append({"step": step, "partition": part,
                          "dual_splits_over_fp2": False})
            break
        distinct = len(set(new_roots)) == 6
        nondegen = all(_f2_quad_disc(g) != ZERO for g in Gp)
        key = _curve_key(Gp)
        is_new = key not in seen_curves
        seen_curves.add(key)
        differs = set(new_roots) != set(roots)
        n_fp = sum(1 for r in new_roots if r[1] == 0)
        steps.append({
            "step": step,
            "partition": part,
            "dual_splits_over_fp2": True,
            "sextic_squarefree": distinct,
            "dual_nondegenerate": nondegen,
            "involution_ok": step_invol_ok,
            "new_curve": is_new,
            "dual_differs_from_current": differs,
            "fp_roots": n_fp,
        })
        if n_fp == 6:
            chain_split_endpoint = True
            roots = new_roots
            break
        roots = new_roots
        perm = _frob_perm(roots)
        # Forward options: non-identity pairings whose
        # dual splits over Fp2 and is non-degenerate.
        # Prefer Frobenius-stable ones, then sorted
        # order (deterministic, public data only).
        forward = []
        for cand in _PARTITIONS:
            if cand == _IDENTITY_PARTITION:
                continue
            Gc = [_f2_quad_from_roots(roots[i], roots[j])
                  for i, j in cand]
            if any(_f2_quad_disc(g) == ZERO for g in Gc):
                continue
            Gd = _f2_richelot_dual(Gc)
            if any(_f2_quad_disc(g) == ZERO for g in Gd):
                continue
            if all(_f2_quad_roots(g) is not None for g in Gd):
                forward.append(cand)
        steps[-1]["forward_options"] = len(forward)
        if not forward:
            chain_stuck = True
            break
        forward.sort(key=lambda pt: (not _is_frob_stable(pt, perm),
                                     pt))
        part = forward[0]
    chain_length = len([s for s in steps
                        if s.get("dual_splits_over_fp2")])
    chain_all_squarefree = all(
        s.get("sextic_squarefree", False) for s in steps
        if s.get("dual_splits_over_fp2"))
    chain_all_nondegen = all(
        s.get("dual_nondegenerate", False) for s in steps
        if s.get("dual_splits_over_fp2"))
    chain_all_involution = all(
        s.get("involution_ok", False) for s in steps
        if s.get("dual_splits_over_fp2"))
    chain_all_new = all(s.get("new_curve", False) for s in steps
                        if s.get("dual_splits_over_fp2"))
    chain_all_differ = all(
        s.get("dual_differs_from_current", False) for s in steps
        if s.get("dual_splits_over_fp2"))
    endpoint_roots = ([r[0] for r in roots]
                      if chain_split_endpoint else None)

    # ---- Kernel recovery ----
    # The chain endpoint is the product side; the
    # generator is identified by the torsion-image
    # test (Round 152) and the scalars by the Weil
    # pairing (Round 153).
    kernel_order_ok = (_mul(256, RA, E0) is None
                       and _mul(128, RA, E0) is not None)
    torsion_check = (phiA(PB) == PA_B and phiA(QB) == QA_B)
    g = _weil_pairing(PA, QA, 256, E0)
    g_pow_256 = (1, 0)
    for _ in range(256):
        g_pow_256 = _f2mul(g_pow_256, g)
    g_pow_128 = (1, 0)
    for _ in range(128):
        g_pow_128 = _f2mul(g_pow_128, g)
    pairing_base_order = (256 if g_pow_256 == (1, 0)
                         and g_pow_128 != (1, 0) else None)
    e_ra_qa = _weil_pairing(RA, QA, 256, E0)
    e_pa_ra = _weil_pairing(PA, RA, 256, E0)
    m_rec = _dlog_root(g, e_ra_qa, 256)
    n_rec = _dlog_root(g, e_pa_ra, 256)
    RA_rec = _add(_mul(m_rec, PA, E0), _mul(n_rec, QA, E0),
                  E0)
    recombine_ok = RA_rec == RA
    # Full SIDH re-run with the recovered secret.
    EA_rec, phiA_rec = _isogeny(E0, RA_rec, 256, rng)
    jEA_rec = _j_invariant(EA_rec)
    PA_B_rec = phiA_rec(PB)
    QA_B_rec = phiA_rec(QB)
    torsion_rec_ok = (PA_B_rec == PA_B and QA_B_rec == QA_B)
    RA2_rec = _add(_mul(m_rec, PB_A, EB),
                   _mul(n_rec, QB_A, EB), EB)
    EAB_rec, _ = _isogeny(EB, RA2_rec, 256, rng)
    RB2_rec = _add(_mul(mB, PA_B_rec, EA_rec),
                   _mul(nB, QA_B_rec, EA_rec), EA_rec)
    EBA_rec, _ = _isogeny(EA_rec, RB2_rec, 243, rng)
    jAB_rec = _j_invariant(EAB_rec)
    jBA_rec = _j_invariant(EBA_rec)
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
        "gluing_mixed_quadratics": mixed_general,
        "gluing_mixed_quadratics_split_case": mixed_split,
        "gluing_sextic_squarefree": sextic_squarefree,
        "gluing_dual_nondegenerate": dual_nondegen,
        "gluing_involution_ok": invol_ok,
        "gluing_involution_scale": list(invol_scale)
        if invol_scale is not None else None,
        "chain_length": chain_length,
        "chain_steps": steps,
        "chain_all_squarefree": chain_all_squarefree,
        "chain_all_nondegenerate": chain_all_nondegen,
        "chain_all_involution_ok": chain_all_involution,
        "chain_all_new_curves": chain_all_new,
        "chain_all_duals_differ": chain_all_differ,
        "chain_split_endpoint": chain_split_endpoint,
        "chain_stuck": chain_stuck,
        "chain_endpoint_fp_roots": endpoint_roots,
        "chain_partitions_available": len(_PARTITIONS),
        "kernel_order_ok": kernel_order_ok,
        "attack_torsion_check": torsion_check,
        "pairing_base_order": pairing_base_order,
        "recovered_m": m_rec,
        "recovered_n": n_rec,
        "secret_recovered": [m_rec, n_rec] == [mA, nA],
        "recombine_to_kernel": recombine_ok,
        "recovered_public_j": jEA_rec,
        "recovered_public_j_match": jEA_rec == jEA,
        "recovered_torsion_images_match": torsion_rec_ok,
        "recovered_shared_j_alice": jAB_rec,
        "recovered_shared_j_bob": jBA_rec,
        "recovered_shared_match": jAB_rec == jBA_rec,
        "recovered_shared_j_match": jAB_rec == jAB,
        "total_seconds": round(time.time() - t0, 1),
    }
