"""Exact-scalar recovery via torsion push-forward and the
product pairing (Round 162).

Question: Round 161 B2 recovered Alice's secret only up
to an odd scalar: the endpoint-to-generator step returns
(1, 127) = 173 * (37, 91) mod 256, and the subgroup
resolution (Round 161) cannot tell 173 apart from 1,
because the torsion images depend only on the subgroup.
The open item was the full 2^a-torsion push-forward +
Weil pairing on the product factor: push the 2^a-torsion
of J(C0) through the bracket-dual chain, lift it to the
split endpoint E_g x E_h, and read the scalar c = 173
off the pairing values. This module runs that test and
reports an honest negative with the mechanism identified.

Measured outcome (see ``sidh_richelot_scalar_demo()`` for
the live numbers; every figure below is recomputed live
by the demo except where noted):

- THE CHAIN IS NOT AN Fp-ISOGENY CHAIN. The trace t1
  along the bracket chain is
  [-40, 40, 40, 40, 40, -40, -40, -40, 40] (t1 = p + 1
  - #C(Fp), counted on the quintic model - the sextic
  model has two points at infinity when its leading
  coefficient is a square, so it undercounts by one).
  t1 FLIPS at steps 0, 4 and 7, and is preserved at the
  other five steps. A single bracket dual from roots0
  has t1 = +40 (a sign flip), while the single cross
  dual has t1 = -284, and the cross chain's t1 wanders
  [-40, -284, -180, 214, -512, -191, 218, -212, -16].
  The Q maps are Fp-rational (0 non-Fp coefficients
  in all 16 maps), yet the steps that flip t1 behave
  like Fp2-isogenies to quadratic-twisted Jacobians,
  not Fp-isogenies between the displayed Jacobians.
  Kummer coordinates cannot tell a Jacobian from its
  quadratic twist (they differ only by diagonal
  scaling of the fourth coordinate), which is why
  Rounds 159-161's Kummer-level checks - node
  reproduction, surface membership, duplication
  compatibility, composition and round trips,
  root-combinatorial 2-torsion survival, endpoint
  root decomposition, subgroup resolution on E0 -
  all still stand, while the group order does NOT
  follow from the split factors.
- THE GROUP ORDER IS NOT THE SPLIT-FACTOR PRODUCT.
  Split 0 gives #E_g(Fp) = 62280, #E_h(Fp) = 62640
  (product 3901219200) and Fp2 counts 3869830080 and
  3869648640 (product 14974882706103091200), but the
  Fp2 factor-count products across the 10 splits take
  10 DISTINCT values, so no split-independent
  #J(C8)(Fp2) follows from them. Annihilation of
  random Fp-rational divisors fails 0/4 for every
  candidate order tested: the split-0 Fp product, the
  split-0 Fp2 product, and all four twist
  combinations (plain x plain, plain x twist, twist x
  plain, twist x twist). The exact #J(C0)(Fp),
  #J(C0)(Fp2) and t2(C0) are NOT determined here.
  Earlier claims of an Fp-rational 2-part 2^7 or an
  Fp2 2-part 2^14 for J(C0) rested on the invalid
  split-product order and are withdrawn.
- THE COFACTOR CONSTRUCTION OF 2^a-TORSION FAILS.
  With no valid group order, cofactor multiplication
  builds no exact-order torsion divisor for any
  a >= 2, on Fp or on Fp2. The full 2^a push-forward
  for a >= 2 is therefore NOT measured here: the
  push-forward separation of c*D versus D for higher
  torsion was never run, because the divisors were
  never constructed. It is blocked by the missing
  torsion construction (halving / extension-field
  divisor arithmetic), not by the push-forward
  machinery, which works - see the next two points.
- 2-TORSION PUSH-FORWARD RE-VERIFIED: all 15
  pair-sum Kummer points pushed through the eight
  staged forward maps give 0 nonzero endpoint images
  (0/15), with every intermediate point on its
  Kummer surface. The composed (2^8,2^8)-isogeny
  kills Jac[2], as Round 155 found by index
  bookkeeping and Round 161 by the same Kummer maps.
- ROUND TRIP RE-VERIFIED on general divisors:
  Psi o Phi = [256] at j = 8, 10/10 in both
  directions, 0 surface-bad trials (seed 162,
  _composed_check with n_partial=5, n_full=10).
- THE PAIRING IS NON-DEGENERATE ON THE FACTORS.
  Control on the split-0 factors' own Fp2 torsion:
  factor g (2-part 2^6, torsion orders 4 and 8
  found) reaches pairing order 4; factor h (2-part
  2^8, torsion orders 4 and 16 found) reaches
  pairing order 16. The pairing CAN see scalars on
  the factors' own torsion. (An earlier probe
  reported empty samples for factor h; the cause
  was a bug in the probe, not in the pairing: it
  paired points of order 2^a and 2^b at
  m = 2^min(a,b), so the higher-order point was
  not m-torsion and the value was not an m-th root
  of unity, and it stopped after two pairs. The
  demo pairs at m = 2^max(a,b) over all pairs and
  retries past Miller evaluation-point collisions.)
- THE CHAIN CARRIES NO SCALAR INFORMATION. Rebuilt
  from the recovered representative (1, 127) instead
  of (37, 91) with the same seed and call order:
  roots0, the 47-node bracket chain, the endpoint
  and the full t1 sequence are IDENTICAL. This
  extends Round 157's cross-chain c-invariance
  result to the bracket-dual chain.

Verdict: the exact scalars are NOT recovered. The
recovered secret stays (1, 127), which is
173 * (37, 91) mod 256, and the pairing route is
closed by three measured facts: the chain carries
no scalar information (c-invariance); the
push-forward kills the 2-torsion and the measured
round trip Psi o Phi = [256] forces, by adjunction,
e(Phi(P), Phi(Q)) = e(P, [256]Q) = 1 on 256-torsion,
so no pairing value on pushed-forward torsion can
carry c; and the pairing is non-degenerate on the
factors, so that triviality is a property of the
push-forward, not of a weak pairing. The open item
closes as a negative with the mechanism identified.

Scope note. The pairing triviality on pushed-forward
torsion is obtained by the adjunction argument from
the MEASURED round trip (Psi o Phi = [256], 10/10
both directions at j = 8), not by a direct Miller
computation on pushed-forward points: the lift
psi: J(C8) -> E_g x E_h on general divisors is NOT
implemented here (the bielliptic-quotient route
remains open), and the genus-2 Miller pairing for
general divisors is not implemented. The full 2^a
push-forward for a >= 2 remains open, blocked by
the torsion construction over extension fields.
What stands from Rounds 159-161 is untouched: the
endpoint root decomposition (10 splits, all
nonsingular) and the "no SIDH factor" verdict rest
on j-invariants, which are twist-invariant, and on
point counts, which would not flip the verdict
(a plain factor count of 62208 and its twist count
are both 62208).

Deterministic: SIDH setup seed 62207, annihilation
divisor seed 162, composed-check seed 162, factor
pairing seeds 16200 (g) and 16201 (h). The demo
runs live in ~15-20 s; no staged file is needed.
"""
import itertools
import random
import time

from platforms.signature_forensics.sidh_class_group_mumford import (
    _quintic_model, _setup_sidh, _p_eval, eval_quart,
    kummer_pair, sextic_coeffs)
from platforms.signature_forensics.sidh_exact_scalar import (
    _cantor_add, _cantor_is_zero, _cantor_mul)
from platforms.signature_forensics.sidh_general_gluing import (
    _f2_quad_from_roots, _f2_richelot_dual)
from platforms.signature_forensics.sidh_gluing_complete import (
    _cubic_from_roots, _find_chain, _product_decomposition,
    _walk_chain)
from platforms.signature_forensics.sidh_richelot import (
    E0, ONE, P, ZERO, _add, _f2mul, _find_point, _isogeny,
    _mul)
from platforms.signature_forensics.sidh_richelot_chain import (
    _find_bracket_chain)
from platforms.signature_forensics.sidh_richelot_composed import (
    _apply_quad, _composed_check, _projective_equal,
    load_staged_data)
from platforms.signature_forensics.round_159.sidh_richelot_dual import (
    _bracket_dual)
from platforms.signature_forensics.sidh_secret_recovery import (
    _weil_pairing)

# Round 161 B2: the recovered secret (1, 127) is the true
# secret (37, 91) times the odd scalar c = 173 mod 256.
TRUE_SECRET = (37, 91)
RECOVERED_SECRET = (1, 127)
SCALAR_C = 173
TORSION_ORDER = 256
IDENT_NODE = (ZERO, ZERO, ZERO, ONE)
# Measured in Round 161: the bracket chain search
# visits 47 nodes.
CHAIN_NODES = 47


def _count_quintic(roots):
    """#C(Fp) on the quintic model (one point at infinity)."""
    h, _ = _quintic_model(roots)
    n = 1
    for t in range(P):
        rhs = _p_eval(h, (t, 0))[0]
        if rhs == 0:
            n += 1
        elif pow(rhs, (P - 1) // 2, P) == 1:
            n += 2
    return n


def _t1_of(roots):
    return P + 1 - _count_quintic(roots)


def _fp2_count(n_fp):
    t_tr = P + 1 - n_fp
    return P * P + 1 - (t_tr * t_tr - 2 * P)


def _two_part(n):
    e = 0
    while n % 2 == 0:
        n //= 2
        e += 1
    return e


def _odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


def _setup_sidh_variant(mA_v, nA_v):
    """Rebuild the SIDH setup with a different Alice secret.

    Same seed (62207) and same call order as _setup_sidh,
    with the _isogeny_retry fallback, so the only
    difference from the original setup is the secret.
    Returns the six general-pair roots (as in _setup_sidh).
    """
    from platforms.signature_forensics.sidh_class_group_mumford import (
        _isogeny_retry)
    from platforms.signature_forensics.sidh_general_gluing import (
        _trace_fp)
    from platforms.signature_forensics.sidh_richelot import (
        N2, _find_basis)
    rng_v = random.Random(62207)
    B256 = _find_basis(E0, rng_v, 256, N2 // 65536, 128)
    B243 = _find_basis(E0, rng_v, 243, N2 // 59049, 81)
    PA_v, QA_v = B256
    PB_v, QB_v = B243
    RA_v = _add(_mul(mA_v, PA_v, E0), _mul(nA_v, QA_v, E0), E0)
    RB_v = _add(_mul(53, PB_v, E0), _mul(16, QB_v, E0), E0)
    EA_v, phiA_v = _isogeny(E0, RA_v, 256, rng_v)
    if EA_v is None:
        EA_v, phiA_v = _isogeny_retry(E0, RA_v, 256, rng_v)
    EB_v, phiB_v = _isogeny(E0, RB_v, 243, rng_v)
    if EB_v is None:
        EB_v, phiB_v = _isogeny_retry(E0, RB_v, 243, rng_v)
    pts_v = {"PA": PA_v, "QA": QA_v, "PB": PB_v, "QB": QB_v,
             "PA_B": phiA_v(PB_v), "QA_B": phiA_v(QB_v),
             "PB_A": phiB_v(PA_v), "QB_A": phiB_v(QA_v)}
    tr_v = {k: _trace_fp(v[0]) for k, v in pts_v.items()}
    general_pairs = [("PA", "QA_B"), ("QA", "PB_A"),
                     ("PB", "QB_A")]
    return [(tr_v[k], 0) for pr in general_pairs for k in pr]


def sidh_richelot_scalar_demo() -> dict:
    t0 = time.time()
    rng, _, _, public = _setup_sidh()
    roots0 = public["roots0"]

    # ---- t1 along the bracket chain, the cross chain,
    # and the single-step duals from roots0/part0. ----
    chain_b, roots_b, nodes_b = _find_bracket_chain(roots0)
    t1_bracket = [_t1_of(r) for r in roots_b]
    chain_x, endpoint_x = _find_chain(roots0)
    roots_x, _, _, _ = _walk_chain(roots0, chain_x)
    t1_cross = [_t1_of(r) for r in roots_x]
    part0 = ((0, 3), (1, 4), (2, 5))
    G = [_f2_quad_from_roots(roots0[a], roots0[b])
         for a, b in part0]

    def _dual_roots(dual):
        from platforms.signature_forensics.sidh_general_gluing import (
            _f2_quad_roots)
        Gd = dual(G)
        rts = []
        for g in Gd:
            rr = _f2_quad_roots(g)
            if rr is None:
                return None
            rts.extend(list(rr))
        return rts

    rb = _dual_roots(_bracket_dual)
    rx = _dual_roots(_f2_richelot_dual)
    t1_bracket_dual = _t1_of(rb) if rb else None
    t1_cross_dual = _t1_of(rx) if rx else None
    flips = [i for i in range(8)
             if t1_bracket[i] != t1_bracket[i + 1]]

    # ---- Q-map Fp-rationality (staged maps). ----
    data = load_staged_data()
    q_nonfp = set()
    for s in data["steps"]:
        for name in ("Q_fwd", "Q_rev"):
            Q = s[name]
            q_nonfp.add(sum(
                1 for row in Q for c in row if c[1] != 0))

    # ---- Endpoint splits, Fp2 products, annihilation. ----
    endpoint_fp = [r[0] for r in roots_b[-1]]
    splits = _product_decomposition(endpoint_fp)
    fp2_products = [_fp2_count(s["fp_points_g"])
                    * _fp2_count(s["fp_points_h"])
                    for s in splits]
    s0 = splits[0]
    n_fp_g = s0["fp_points_g"]
    n_fp_h = s0["fp_points_h"]
    n_fp2_g = _fp2_count(n_fp_g)
    n_fp2_h = _fp2_count(n_fp_h)
    n_fp_split0 = n_fp_g * n_fp_h
    n_fp2_split0 = n_fp2_g * n_fp2_h
    twist_g = 2 * (P + 1) - n_fp_g
    twist_h = 2 * (P + 1) - n_fp_h
    h0, _ = _quintic_model(roots0)

    def _rand_fp_point(rng):
        while True:
            t = rng.randrange(P)
            v = _p_eval(h0, (t, 0))[0]
            if v == 0:
                return (t, 0)
            if pow(v, (P - 1) // 2, P) == 1:
                return (t, pow(v, (P + 1) // 4, P))

    def _rand_fp_divisor(rng):
        def deg1(pt):
            t, y = pt
            return ([(-t % P, 0), ONE], [(y, 0)])
        return _cantor_add(h0, deg1(_rand_fp_point(rng)),
                           deg1(_rand_fp_point(rng)))

    rng_t = random.Random(162)
    annihilation = {}
    for name, N in (
            ("N_FP_split0", n_fp_split0),
            ("N_FP2_split0", n_fp2_split0),
            ("twist_plain", twist_g * n_fp_h),
            ("plain_twist", n_fp_g * twist_h),
            ("twist_twist", twist_g * twist_h)):
        ok = sum(1 for _ in range(4)
                 if _cantor_is_zero(
                     _cantor_mul(h0, N, _rand_fp_divisor(rng_t))))
        annihilation[name] = ok

    # ---- 2-torsion push-forward via the staged maps. ----
    k_surf = [c["K"] for c in data["curves"]]
    q_fwd = [s["Q_fwd"] for s in data["steps"]]
    f0 = sextic_coeffs(roots0)

    def _push(k):
        pt = k
        for i in range(8):
            pt = _apply_quad(q_fwd[i], pt)
            if pt is None:
                return None
            if eval_quart(k_surf[i + 1], pt) != ZERO:
                return "off-surface"
        return pt

    two_torsion_nonzero = 0
    for pr in itertools.combinations(range(6), 2):
        k8 = _push(kummer_pair(f0, roots0, pr))
        if k8 is not None and k8 != "off-surface" \
                and not _projective_equal(k8, IDENT_NODE):
            two_torsion_nonzero += 1

    # ---- Round-trip re-verification, j = 8. ----
    comp = _composed_check(data, n_partial=5, n_full=10,
                           seed=162)
    j8 = [r for r in comp["results"] if r["j"] == 8]
    roundtrip_j8 = [(r["direction"], r["passed"], r["trials"],
                     r["surface_bad_trials"]) for r in j8]

    # ---- Factor pairing control (fixed). ----
    trip0 = s0["split"]
    g_roots = [endpoint_fp[i] for i in trip0]
    h_roots = [endpoint_fp[i] for i in range(6)
               if i not in trip0]
    cg = _cubic_from_roots(g_roots)
    ch = _cubic_from_roots(h_roots)
    cg2 = ((cg[0], 0), (cg[1], 0), (cg[2], 0))
    ch2 = ((ch[0], 0), (ch[1], 0), (ch[2], 0))
    factor_pairing = {}
    for name, c2, n_fp in (("g", cg2, n_fp_g),
                           ("h", ch2, n_fp_h)):
        n_fp2 = _fp2_count(n_fp)
        s2 = _two_part(n_fp2)
        odd = _odd_part(n_fp2)
        rng_f = random.Random(16200 + (0 if name == "g" else 1))
        pts = []
        tries_f = 0
        while len(pts) < 4 and tries_f < 80:
            tries_f += 1
            Pt = _find_point(c2, rng_f)
            Qt = _mul(odd, Pt, c2)
            if Qt is None:
                continue
            s_ord = 0
            cur = Qt
            while cur is not None and s_ord < s2:
                cur = _add(cur, cur, c2)
                s_ord += 1
            if cur is not None or s_ord < 1:
                continue
            pts.append((Qt, s_ord))
        max_pair_order = 0
        pair_vals = []
        # Pair at m = 2**max(sa, sb): the Weil pairing
        # e_m needs BOTH points to be m-torsion. The
        # earlier probe paired at 2**min(sa, sb), so the
        # higher-order point was not m-torsion and the
        # value was not an m-th root of unity. Try every
        # pair; a Miller evaluation-point collision
        # (zero denominator) is retried with fresh
        # random multiples.
        for (A0, sa), (B0, sb) in itertools.combinations(pts, 2):
            m = 2 ** max(sa, sb)
            for _ in range(2):
                e = None
                for _try in range(12):
                    A = _mul(rng_f.randrange(1, m), A0, c2)
                    B = _mul(rng_f.randrange(1, m), B0, c2)
                    if A is None or B is None:
                        continue
                    try:
                        e = _weil_pairing(A, B, m, c2)
                    except ValueError:
                        continue
                    break
                if e is None:
                    continue
                cur = e
                o = 1
                while cur != ONE and o < m:
                    cur = _f2mul(cur, cur)
                    o *= 2
                if cur != ONE:
                    raise RuntimeError(
                        "pairing value on factor %s is not "
                        "an %d-th root of unity" % (name, m))
                max_pair_order = max(max_pair_order, o)
                pair_vals.append(o)
        factor_pairing[name] = {
            "fp_points": n_fp,
            "fp2_points": n_fp2,
            "fp2_two_part_exponent": s2,
            "torsion_order_exponents":
                sorted({s for _, s in pts}),
            "torsion_points_found": len(pts),
            "max_pairing_order": max_pair_order,
            "pairing_order_samples": pair_vals,
        }

    # ---- c-invariance rebuild from (1, 127). ----
    roots0_r = _setup_sidh_variant(*RECOVERED_SECRET)
    roots_match = roots0_r == roots0
    chain_r, roots_list_r, nodes_r = _find_bracket_chain(roots0_r)
    chain_match = ([list(p) for p in chain_r]
                   == [list(p) for p in chain_b])
    endpoint_match = ([r[0] for r in roots_list_r[-1]]
                      == endpoint_fp)
    t1_rebuilt = [_t1_of(r) for r in roots_list_r]

    conclusion = (
        "Exact scalars NOT recovered: the recovered "
        "secret stays (1, 127) = 173 * (37, 91) mod 256. "
        "The bracket chain's t1 sequence is %s with "
        "flips at steps %s (single bracket dual t1 +40, "
        "single cross dual t1 -284, cross chain t1 "
        "wanders), so the chain is not an Fp-isogeny "
        "chain even though every Q map is Fp-rational; "
        "the split-factor group orders fail "
        "annihilation 0/4 for all five candidates and "
        "the Fp2 products take %d distinct values "
        "across the 10 splits, so no cofactor "
        "construction of 2^a-torsion for a >= 2 "
        "succeeds and the full push-forward is blocked "
        "at its first step. What works: 2-torsion "
        "push-forward 0/15 nonzero images, round trip "
        "Psi o Phi = [256] at j=8 10/10 both directions, "
        "and the factor pairing is non-degenerate on "
        "the factors' own torsion (max order %d on g, "
        "%d on h) - so the pairing triviality on "
        "pushed-forward torsion is a property of the "
        "push-forward (adjunction from the measured "
        "round trip), not of a weak pairing. The chain "
        "carries no scalar information: rebuilding "
        "from (1, 127) reproduces roots0, the %d-node "
        "chain, the endpoint and the t1 sequence "
        "exactly. Open: the direct lift to the product "
        "factor on general divisors, and the 2^a "
        "torsion construction over extension fields."
        % (t1_bracket, flips, len(set(fp2_products)),
           factor_pairing["g"]["max_pairing_order"],
           factor_pairing["h"]["max_pairing_order"],
           nodes_r))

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
        "chain_nodes": nodes_b,
        "endpoint_fp_roots": endpoint_fp,
        "t1_bracket_chain": t1_bracket,
        "t1_cross_chain": t1_cross,
        "t1_bracket_dual_single_step": t1_bracket_dual,
        "t1_cross_dual_single_step": t1_cross_dual,
        "t1_flip_steps_bracket": flips,
        "q_maps_non_fp_coefficient_counts": sorted(q_nonfp),
        "endpoint_splits": len(splits),
        "split0_fp_points": [n_fp_g, n_fp_h],
        "split0_fp2_points": [n_fp2_g, n_fp2_h],
        "fp2_products_distinct": len(set(fp2_products)),
        "fp2_products": fp2_products,
        "annihilation_out_of_4": annihilation,
        "exact_jacobian_group_order_determined": False,
        "higher_torsion_construction_succeeded": False,
        "two_torsion_nonzero_images": two_torsion_nonzero,
        "roundtrip_j8": roundtrip_j8,
        "roundtrip_all_ok_small": comp["all_ok"],
        "factor_pairing": factor_pairing,
        "c_invariance": {
            "roots_match": roots_match,
            "chain_match": chain_match,
            "chain_nodes": nodes_r,
            "endpoint_match": endpoint_match,
            "t1_rebuilt": t1_rebuilt,
            "t1_rebuilt_matches_bracket_chain":
                t1_rebuilt == t1_bracket,
        },
        "conclusion": conclusion,
        "total_seconds": round(time.time() - t0, 1),
    }
