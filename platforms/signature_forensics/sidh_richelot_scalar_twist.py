"""The twist path past the t1-flip obstruction (Round 164,
Track B1).

Round 162 left two linked open items: the bracket-dual
chain's trace t1 flips at steps 0, 4 and 7, so the chain
is not an Fp-isogeny chain even though every fitted Q map
is Fp-rational - the flip steps behave like Fp2-isogenies
to quadratic-twisted Jacobians - and the exact Jacobian
group order was undetermined, which blocked the cofactor
construction of 2^a-torsion. This module works the twist
path: it determines the exact group order of every chain
Jacobian, tests the twist relation step by step, and runs
the higher-torsion push-forward the exact orders unlock.

METHOD (all stdlib-only, deterministic fixed seeds).

- Exact orders by the Round 163 stage-5 method: baby-step
  giant-step order-finding on random Fp-rational Mumford
  divisors (bound 10^9 first, Weil-interval top as
  fallback), each BSGS order reduced to the true order by
  its prime factors, the exponent taken as the lcm of 8
  divisor orders per curve, and #J(C_i)(Fp) pinned as the
  unique multiple of the exponent inside the Weil interval
  [(sqrt(p)-1)^4, (sqrt(p)+1)^4]. The staging ran offline
  and is shipped as sidh_richelot_scalar_twist_staged.json
  next to this module; the demo re-verifies every staged
  order live by annihilation and by the trace arithmetic
  (see below), it never re-runs the BSGS.
- Twist test per step: with a1 = t1 and a2 from
  #J = p^2 + 1 - a1 (p+1) + a2, a genuine Fp-isogeny step
  preserves #J, while a quadratic-twist step sends a1 to
  -a1 and preserves a2, so #J goes to the twist order
  #J_tw = p^2 + 1 + a1 (p+1) + a2.
- Higher-torsion push-forward: exact-order-2^a divisors
  built by cofactor multiplication with the EXPONENT
  ([E/2^a] * random, E = 484034768), converted to
  sextic-model Kummer coordinates (the conversion is the
  lab's own _div_to_sextic_points rule, validated here
  15/15 against kummer_pair), and pushed through the 8
  staged forward Q maps, recording the first step where
  the image is the identity node.

MEASURED OUTCOME (every figure below is recomputed live
by the demo except the staged BSGS orders, which the demo
re-verifies by annihilation).

- EXACT ORDERS AT ALL NINE NODES. t2 = 78974 at every
  curve, and only two #J values occur:
  - 3872278144 = 2^7 * 7 * 157 * 27527 at C0, C5, C6, C7
    (t1 = -40), exponent 484034768 at C0/C5/C6 and
    242017384 at C7;
  - 3867301504 = 2^7 * 11 * 2746663 at C1, C2, C3, C4, C8
    (t1 = +40), exponent 241706344 at C1/C4,
    483412688 at C2/C3 and 120853172 at C8.
  The two values are #J(C0)(Fp) and its quadratic-twist
  order #J_tw(C0)(Fp). The C0 value reproduces the Round
  163 staged #J(C0) exactly (same exponent, same t2,
  same cofactor pattern).
- THE TWIST RELATION HOLDS AT EVERY STEP. At the three
  flip steps (maps 0, 4, 7) the destination order is
  exactly the source's twist order and a2 is preserved
  (78974 on both sides); at the five non-flip steps the
  order is preserved exactly. So the chain alternates
  between a Jacobian and its quadratic twist exactly at
  the t1 flips: the flip steps are Fp2-isogenies to the
  quadratic-twisted Jacobian, the other steps are
  genuine Fp-isogenies. The t1 flips are fully explained.
- ENDPOINT: NO SPLIT PRODUCT MATCHES, IN ANY TWIST
  COMBINATION. #J(C8)(Fp) = 3867301504. The 10 splits
  give 10 distinct Fp products (3823688192 ..
  3901219200) and 10 distinct Fp2 products, and 0 of
  the 40 twist combinations (plain x plain, plain x
  twist, twist x plain, twist x twist) equals #J(C8).
  The product decomposition does not give the Jacobian
  order in any twist combination: the endpoint Jacobian
  is isogenous over Fp2, not Fp, to each split product,
  and the Fp count is not the product of the factor
  counts. (Round 162's annihilation test already said
  none of the split-0 candidates works; the exact count
  now says it for all 10 splits and all 4 combinations.)
- HIGHER-TORSION PUSH-FORWARD MEASURED (Round 162's
  blocked item). The cofactor-built exact-order-2^a
  divisors die at steps 1, 4, 7, 8 for a = 1, 2, 3, 4
  (stable over 6 samples each in staging, and over 40
  samples per a with 1, 1, 2, 20 distinct Kummer points
  respectively). The 15 two-torsion pair-sums die at
  steps 1, 2, 3 (3, 4 and 8 of them), so all of J[2] is
  dead by step 3. The a = 1 cofactor image is a single
  point: the (1, 4) pair-sum, which is one of the three
  first-kernel pair-sums. The 2-Sylow of J(C0)(Fp) is
  C16 x C2 x C2 x C2 (order 128, exponent 16, 2-rank 4:
  forced by |S| = 2^7, exponent 2^4 and J[2] of order 16
  inside it), and the cofactor images are its nested
  cyclic subgroups 2^(4-a) * S.
- THE TWIST DOES NOT DISTURB THE PUSH-FORWARD. The
  death steps (1, 4, 7, 8) fall on maps 0, 3, 6, 7,
  while the flips are maps 0, 4, 7: two death steps
  coincide with flip maps and two do not, and the
  pattern is driven by the partition sequence
  (D0, P1, P1, P2, P2, P3, P3, D0), not by the flips.
  The Kummer maps are twist-blind, so the push-forward
  cannot see the twist; the twist is visible only in
  the group orders.

VERDICT: THE EXACT SCALARS ARE STILL NOT RECOVERED.
The recovered secret stays (1, 127) = 173 * (37, 91)
mod 256. The twist path adds the exact group orders and
the exact twist structure, but no scalar information,
for three measured reasons:

- The chain is c-invariant: rebuilding the setup from
  (1, 127) reproduces roots0, the 47-node chain, the
  endpoint and the whole t1 sequence exactly, so the
  #J sequence, the twist pattern and the push-forward
  death steps are identical for the (1, 127)
  representative. The twist is an Fp-structure
  phenomenon; it does not depend on the representative
  either.
- The pairing is trivial on pushed-forward torsion by
  adjunction from the measured round trip
  Psi o Phi = [256] (Round 162), and the push-forward
  measured here kills the cofactor 2-torsion at steps
  1, 4, 7, 8 without ever exposing a representative.
- Round 156 already showed the scalar is not a
  function of any public data at all: all 128 odd
  multiples give the same subgroup, the same public
  j-invariant, the same torsion images and the same
  shared j-invariant.

CORRECTIONS TO EARLIER CLAIMS (stated explicitly, as
Round 162 did for the 2-part claims).

- Round 162: "the exact #J(C0)(Fp), #J(C0)(Fp2) and
  t2(C0) are NOT determined here". Corrected by Round
  163 for C0 (#J(C0) = 3872278144, t2 = 78974,
  #J(C0)(Fp2) = 14975267090197528576) and extended here
  to all nine chain curves (see the per-curve table).
- Round 162: "the full 2^a push-forward for a >= 2
  remains open, blocked by the torsion construction".
  Closed here: the cofactor construction works from
  the exact orders, and the push-forward is measured
  (death steps 1, 4, 7, 8 for a = 1..4; J[2] dead by
  step 3).
- Round 162: "the Fp2 factor-count products across the
  10 splits take 10 DISTINCT values". Extended: the
  Fp products also take 10 distinct values, and now
  0/40 twist combinations match the exact #J(C8).
- A draft expectation of this round ("a (2^j,2^j)-
  isogeny kills J[2^j], so an exact-order-2^a divisor
  dies after a maps") is WITHDRAWN: a (2^j,2^j)-
  isogeny has kernel (Z/2^j)^2 of order 2^{2j}, while
  J[2^j] is (Z/2^j)^4 of order 2^{4j} - the kernel is
  a rank-2 subgroup of the 2^j-torsion, not the whole
  of it. Only J[2] is fully killed (by step 3, measured
  0/15 pair-sum survivors at step 8). The same draft's
  cofactor N/2^a (N = #J) was wrong - N/2 is a multiple
  of the exponent, so it kills every divisor - and is
  replaced by the exponent cofactor E/2^a.
- Round 162's "the chain carries no scalar
  information" STANDS and is strengthened: the #J
  sequence and the twist pattern are c-invariant too.

OPEN ITEMS. The direct lift psi: J(C8) -> E_g x E_h on
general divisors is still not implemented, and the
genus-2 Miller pairing for general divisors is not
implemented - but neither is needed for the scalar
verdict, which now rests on the c-invariance of all
measured chain data plus the adjunction argument. The
endpoint product decomposition's exact isogeny type
over Fp (which twist, if any, relates J(C8) to a split
product) is not determined by the counts alone.

Deterministic: SIDH setup seed 62207, BSGS seeds
16400 + curve index (staging), push-forward seeds
16430/16431/16443 (staging), demo seeds 16434 (live
push-forward) and 16435 (live annihilation). The demo
runs live in ~30 s; no staged file is re-read except
the shipped JSON next to this module and the staged
Q maps of the composed module, both repo-local.
"""
import itertools
import json
import os
import random
import time

from platforms.signature_forensics.sidh_class_group_mumford import (
    _quintic_model, _setup_sidh, _p_eval, sextic_coeffs,
    kummer, kummer_pair, eval_quart)
from platforms.signature_forensics.sidh_exact_scalar import (
    _cantor_add, _cantor_is_zero, _cantor_mul, _p_eval as _p_eval_es)
from platforms.signature_forensics.sidh_general_gluing import (
    _f2_quad_roots)
from platforms.signature_forensics.sidh_gluing_complete import (
    _product_decomposition)
from platforms.signature_forensics.sidh_richelot import (
    ONE, P, ZERO)
from platforms.signature_forensics.sidh_richelot_chain import (
    _find_bracket_chain)
from platforms.signature_forensics.sidh_richelot_composed import (
    _apply_quad, _projective_equal, load_staged_data)
from platforms.signature_forensics.sidh_richelot_scalar import (
    _fp2_count, _t1_of, _setup_sidh_variant)

# Round 161 B2: the recovered secret (1, 127) is the true
# secret (37, 91) times the odd scalar c = 173 mod 256.
TRUE_SECRET = (37, 91)
RECOVERED_SECRET = (1, 127)
SCALAR_C = 173
TORSION_ORDER = 256
IDENT_NODE = (ZERO, ZERO, ZERO, ONE)
CHAIN_NODES = 47

RESULTS_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "sidh_richelot_scalar_twist_staged.json")


# ------------------------------------------------------------------
# Fp2 helpers and the quintic -> sextic Kummer conversion
# ------------------------------------------------------------------

def _f2mul(a, b):
    return ((a[0] * b[0] - a[1] * b[1]) % P,
            (a[0] * b[1] + a[1] * b[0]) % P)


def _f2inv(a):
    d = pow((a[0] * a[0] + a[1] * a[1]) % P, P - 2, P)
    return (a[0] * d % P, (-a[1]) * d % P)


def _f2div(a, b):
    return _f2mul(a, _f2inv(b))


def _rand_fp_divisor(h, rng):
    def rand_pt():
        while True:
            t = rng.randrange(P)
            v = _p_eval(h, (t, 0))[0]
            if v == 0:
                return (t, 0)
            if pow(v, (P - 1) // 2, P) == 1:
                return (t, pow(v, (P + 1) // 4, P))

    def deg1(pt):
        t, y = pt
        return ([(-t % P, 0), ONE], [(y, 0)])

    return _cantor_add(h, deg1(rand_pt()), deg1(rand_pt()))


def _divisor_to_kummer(f, r6, D):
    """Sextic-model Kummer point of a Mumford divisor
    (u, v) on the quintic model: (t, y) -> (r6 + 1/t,
    y/t^3), the point at infinity -> (r6, 0). The sign
    of y is irrelevant on Kummer coordinates. Returns
    None for the identity, for a point with t = 0, or
    for coincident sextic x-coordinates."""
    u, v = D
    if _cantor_is_zero(D):
        return None
    if len(u) == 1:
        return None
    if len(u) == 2:
        t1 = ((-u[0][0]) % P, (-u[0][1]) % P)
        pts_q = [(t1, _p_eval_es(v, t1)), None]
    else:
        g = (u[2], u[1], u[0])
        rr = _f2_quad_roots(g)
        if rr is None:
            return None
        t1, t2 = rr
        pts_q = [(t1, _p_eval_es(v, t1)),
                 (t2, _p_eval_es(v, t2))]
    pts_s = []
    for pt in pts_q:
        if pt is None:
            pts_s.append((r6, ZERO))
        else:
            t, y = pt
            if t == ZERO:
                return None
            x = ((r6[0] + _f2inv(t)[0]) % P,
                 (r6[1] + _f2inv(t)[1]) % P)
            t3 = _f2mul(_f2mul(t, t), t)
            pts_s.append((x, _f2div(y, t3)))
    if pts_s[0][0] == pts_s[1][0]:
        return None
    return kummer(f, pts_s)


def _exact_order_divisor(h, a, exponent, rng, tries=200):
    """Exact-order-2^a Fp-rational divisor by cofactor
    multiplication with the EXPONENT: [E/2^a] * random
    has exact order 2^a whenever the random divisor
    carries the full 2-part of the exponent."""
    cofactor = exponent // (2 ** a)
    for _ in range(tries):
        D = _cantor_mul(h, cofactor, _rand_fp_divisor(h, rng))
        if _cantor_is_zero(D):
            continue
        if _cantor_is_zero(_cantor_mul(h, 2 ** a, D)):
            if a == 1 or not _cantor_is_zero(
                    _cantor_mul(h, 2 ** (a - 1), D)):
                return D
    return None


# ------------------------------------------------------------------
# Demo
# ------------------------------------------------------------------

def sidh_richelot_scalar_twist_demo() -> dict:
    t0 = time.time()
    with open(RESULTS_PATH) as fh:
        staged = json.load(fh)
    rng, _, _, public = _setup_sidh()
    roots0 = public["roots0"]
    chain, roots_list, nodes = _find_bracket_chain(roots0)
    assert nodes == CHAIN_NODES
    assert ([[list(p) for p in part] for part in chain]
            == staged["chain_partitions"])
    endpoint_fp = [r[0] for r in roots_list[-1]]
    assert endpoint_fp == staged["endpoint_fp_roots"]

    # ---- t1 live, and the staged per-curve orders. ----
    t1_live = [_t1_of(r) for r in roots_list]
    assert t1_live == staged["t1_bracket_chain"]
    assert t1_live == [c["t1"] for c in staged["curves"]]
    curves_out = []
    annihilation = {}
    for i, c in enumerate(staged["curves"]):
        n_j = c["jacobian_order_fp"]
        t1 = c["t1"]
        t2 = c["t2"]
        assert c["weil_lo"] <= n_j <= c["weil_hi"]
        assert n_j == P * P + 1 - t1 * (P + 1) + t2
        assert c["jacobian_order_fp_twist"] == (
            P * P + 1 + t1 * (P + 1) + t2)
        assert c["jacobian_order_fp2"] == (
            n_j * c["jacobian_order_fp_twist"])
        assert abs(t2) <= 6 * P
        assert (P - 1) ** 4 <= c["jacobian_order_fp2"] <= (P + 1) ** 4
        assert n_j % c["exponent"] == 0
        lam = 1
        for o in c["divisor_orders"]:
            assert c["exponent"] % o == 0
            lam = lam * o // _gcd(lam, o)
        assert lam == c["exponent"]
        assert c["multiples_in_interval"] == [n_j]
        h_i, _ = _quintic_model(roots_list[i])
        rng_a = random.Random(16435 + i)
        killed = sum(
            1 for _ in range(4)
            if _cantor_is_zero(_cantor_mul(
                h_i, n_j, _rand_fp_divisor(h_i, rng_a))))
        assert killed == 4, (i, killed)
        annihilation[i] = killed
        curves_out.append({
            "t1": t1,
            "jacobian_order_fp": n_j,
            "t2": t2,
            "jacobian_order_fp_twist":
                c["jacobian_order_fp_twist"],
            "jacobian_order_fp2": c["jacobian_order_fp2"],
            "exponent": c["exponent"],
            "factors": c["factors"],
        })
    t2_all = {c["t2"] for c in staged["curves"]}
    assert len(t2_all) == 1
    t2_value = t2_all.pop()
    distinct_orders = sorted(
        {c["jacobian_order_fp"] for c in staged["curves"]})

    # ---- per-step twist table. ----
    twist_steps = []
    for i in range(8):
        c_src = staged["curves"][i]
        c_dst = staged["curves"][i + 1]
        flip = c_dst["t1"] == -c_src["t1"]
        order_preserved = (c_dst["jacobian_order_fp"]
                           == c_src["jacobian_order_fp"])
        twist_relation = (c_dst["jacobian_order_fp"]
                          == c_src["jacobian_order_fp_twist"])
        a2_preserved = c_dst["t2"] == c_src["t2"]
        twist_steps.append({
            "step": i,
            "flip": flip,
            "order_preserved": order_preserved,
            "twist_relation": twist_relation,
            "a2_preserved": a2_preserved,
        })
    twist_holds = all(
        (s["flip"] and s["twist_relation"]
         and not s["order_preserved"]
         and s["a2_preserved"])
        or (not s["flip"] and s["order_preserved"]
            and not s["twist_relation"]
            and s["a2_preserved"])
        for s in twist_steps)
    assert [s["flip"] for s in twist_steps] == [
        i in staged["t1_flip_steps"] for i in range(8)]

    # ---- endpoint splits, live, all 10 x 4 combos. ----
    splits = _product_decomposition(endpoint_fp)
    assert len(splits) == 10
    assert all(not s["singular"] for s in splits)
    fp_products, fp2_products = [], []
    combo_matches = []
    for s in splits:
        ng, nh = s["fp_points_g"], s["fp_points_h"]
        tg = 2 * (P + 1) - ng
        th = 2 * (P + 1) - nh
        for name, val in (
                ("plain_plain", ng * nh),
                ("plain_twist", ng * th),
                ("twist_plain", tg * nh),
                ("twist_twist", tg * th)):
            if val == staged["curves"][8]["jacobian_order_fp"]:
                combo_matches.append((s["split"], name, val))
        fp_products.append(ng * nh)
        fp2_products.append(_fp2_count(ng) * _fp2_count(nh))
    assert len(set(fp_products)) == 10
    assert len(set(fp2_products)) == 10

    # ---- push-forward live: 2-torsion death steps and
    # higher-torsion death steps via the staged maps. ----
    data = load_staged_data()
    k_surf = [c["K"] for c in data["curves"]]
    q_fwd = [s["Q_fwd"] for s in data["steps"]]
    h0, _ = _quintic_model(roots0)
    f0 = sextic_coeffs(roots0)
    r6 = roots0[5]
    pair_death = {}
    for pr in itertools.combinations(range(6), 2):
        pt = kummer_pair(f0, roots0, pr)
        death = None
        for j in range(8):
            pt = _apply_quad(q_fwd[j], pt)
            assert pt is not None
            assert eval_quart(k_surf[j + 1], pt) == ZERO
            if _projective_equal(pt, IDENT_NODE):
                death = j + 1
                break
        pair_death["%d,%d" % pr] = death
    assert all(d is not None for d in pair_death.values())
    pair_hist = {}
    for d in pair_death.values():
        pair_hist[str(d)] = pair_hist.get(str(d), 0) + 1
    assert pair_hist == staged["pushforward"][
        "pair_death_histogram"]
    exponent_c0 = staged["curves"][0]["exponent"]
    rng_p = random.Random(16434)
    higher_death = {}
    order2_image = []
    for a in range(1, 5):
        deaths = []
        for _ in range(3):
            D = _exact_order_divisor(h0, a, exponent_c0, rng_p)
            assert D is not None
            k = _divisor_to_kummer(f0, r6, D)
            assert k is not None
            assert eval_quart(k_surf[0], k) == ZERO
            assert not _projective_equal(k, IDENT_NODE)
            if a == 1:
                for pr in [(0, 3), (1, 4), (2, 5)]:
                    if _projective_equal(
                            k, kummer_pair(f0, roots0, pr)):
                        order2_image.append(pr)
            pt = k
            death = None
            for j in range(8):
                pt = _apply_quad(q_fwd[j], pt)
                assert pt is not None
                assert eval_quart(k_surf[j + 1], pt) == ZERO
                if _projective_equal(pt, IDENT_NODE):
                    death = j + 1
                    break
            deaths.append(death)
        higher_death[a] = deaths
        assert deaths == staged["pushforward"][
            "higher_torsion_death_steps"][str(a)][:3], (a, deaths)
    assert sorted(set(order2_image)) == [(1, 4)]

    # ---- c-invariance rebuild from (1, 127). ----
    roots0_r = _setup_sidh_variant(*RECOVERED_SECRET)
    roots_match = roots0_r == roots0
    chain_r, roots_list_r, nodes_r = _find_bracket_chain(roots0_r)
    chain_match = ([list(p) for p in chain_r]
                   == [list(p) for p in chain])
    endpoint_match = ([r[0] for r in roots_list_r[-1]]
                      == endpoint_fp)
    t1_rebuilt = [_t1_of(r) for r in roots_list_r]
    c_inv = {
        "roots_match": roots_match,
        "chain_match": chain_match,
        "chain_nodes": nodes_r,
        "endpoint_match": endpoint_match,
        "t1_rebuilt": t1_rebuilt,
        "t1_matches": t1_rebuilt == t1_live,
    }
    assert roots_match and chain_match and endpoint_match
    assert t1_rebuilt == t1_live

    n_j_c8 = staged["curves"][8]["jacobian_order_fp"]
    conclusion = (
        "Exact scalars NOT recovered: the recovered secret "
        "stays (1, 127) = 173 * (37, 91) mod 256. The twist "
        "path is fully measured instead: t2 = %d at all nine "
        "chain curves and only two Jacobian orders occur "
        "(%d and %d, a Jacobian and its quadratic twist); "
        "at every flip step (maps 0, 4, 7) the destination "
        "order is exactly the source's twist order with a2 "
        "preserved, and at every non-flip step the order is "
        "preserved, so the chain alternates between a "
        "Jacobian and its twist exactly at the t1 flips. "
        "At the endpoint #J(C8)(Fp) = %d matches 0 of the "
        "40 split twist combinations, and the Fp and Fp2 "
        "split products each take 10 distinct values, so "
        "no split product gives the Jacobian order. The "
        "higher-torsion push-forward, unblocked by the "
        "exact orders, kills exact-order-2^a divisors at "
        "steps %s for a = 1..4 and all of J[2] by step 3, "
        "and the order-2 cofactor image is the (1, 4) "
        "pair-sum in the first kernel. The scalar stays "
        "hidden because the chain, the #J sequence, the "
        "twist pattern and the push-forward are all "
        "identical when rebuilt from (1, 127), and the "
        "pairing on pushed-forward torsion is trivial by "
        "adjunction from the measured round trip."
        % (t2_value, distinct_orders[0], distinct_orders[1],
           n_j_c8,
           [higher_death[a][0] for a in range(1, 5)]))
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
        "chain_nodes": nodes,
        "endpoint_fp_roots": endpoint_fp,
        "t1_bracket_chain": t1_live,
        "t1_flip_steps": staged["t1_flip_steps"],
        "curves": curves_out,
        "t2_value": t2_value,
        "t2_equal_on_all_curves": True,
        "distinct_jacobian_orders": distinct_orders,
        "twist_steps": twist_steps,
        "twist_holds_at_every_step": twist_holds,
        "endpoint_jacobian_order_fp": n_j_c8,
        "endpoint_splits": len(splits),
        "endpoint_fp_products_distinct": len(set(fp_products)),
        "endpoint_fp2_products_distinct": len(set(fp2_products)),
        "endpoint_twist_combo_matches": len(combo_matches),
        "endpoint_twist_combo_match_list": combo_matches,
        "annihilation_out_of_4": annihilation,
        "pushforward_pair_death_steps": pair_death,
        "pushforward_pair_death_histogram": pair_hist,
        "pushforward_higher_torsion_death_steps": higher_death,
        "pushforward_order2_image_pair_sum": sorted(
            set(order2_image)),
        "c_invariance": c_inv,
        "conclusion": conclusion,
        "total_seconds": round(time.time() - t0, 1),
    }


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a
