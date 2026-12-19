"""Odd-torsion push-forward through the Richelot chain:
7-torsion and the genus-2 Miller pairing e_7 (Round 167,
Track B2).

IDEA. Every exact-scalar attack in Rounds 162 to 166 ran
on 2-torsion, where the adjunction exponent [2^j] kills
the pairing: the pushed 2-torsion dies at steps 1, 4, 7,
8, and the pairing on what survives is trivial by
adjunction from the measured round trip Psi o Phi = [256].
This module tries a genuinely different attack surface:
odd torsion. A (2,2)-isogeny has degree 4, coprime to
every odd prime l, so it is an isomorphism on l-torsion:
odd torsion survives the push-forward where 2-torsion
dies, and the adjunction prediction on l-torsion is
e(Phi_j(P), Phi_j(Q)) = e(P, [4^j] Q), in which [4^j] is
a unit mod l, so the pairing is not killed by the
exponent. If the odd-torsion pairing carried scalar
information, it would survive the chain instead of
dying with the 2-torsion.

The prime to use is forced by the group orders. The
exact Jacobian orders are 3872278144 = 2^7 * 7 * 157 *
27527 on the t1 = -40 curves and 3867301504 = 2^7 * 11 *
2746663 on the t1 = +40 curves, so 7 is the only odd
prime dividing #J(C0)(Fp) and 11 the only one dividing
#J(C1)(Fp). This module works with 7-torsion from C0:
exact-order-7 Fp-rational divisors, pushed through all
eight staged Q maps with Fp4 Kummer-to-Mumford recovery
at every step, with the genus-2 Miller pairing e_7
measured at every step against the adjunction prediction
e(P, [4^j] Q).

METHOD (all stdlib-only, deterministic fixed seeds).

- Odd-prime valuations of #J(Fp^k) for k in
  1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, for both t1
  classes, by Newton identities on the four Frobenius
  eigenvalues (the same integer method Round 166 used
  for the Fp4 point-count test, extended to general k).
  This locates the first field where an odd prime could
  support a rank-2 torsion subgroup, hence a non-trivial
  pairing.
- Exact-order-7 Fp-rational divisors by cofactor
  multiplication [N/7] * random, N = #J(C0)(Fp).
  Three samples of pairs (P, Q) with e_7(P, Q) measured
  on C0, pushed step by step (Fp2 Kummer conversion at
  step 1, Fp4 divisor-to-Kummer conversion afterwards,
  quadratic Kummer map, Fp4 recovery), with e_7 measured
  over Fp4 on the pushed divisors at every step.
- The Fp2 check: 12 pairs of exact-order-7 Fp2-rational
  divisors on C0, e_7 measured on each pair.
- c-invariance: the setup rebuilt from the recovered
  secret (1, 127), the same divisors rebuilt with the
  same seeds, and the pushed Kummer points at every step
  compared with the (37, 91) run up to projective
  scaling.

The staging ran offline and is shipped as
sidh_richelot_scalar_newidea_staged.json next to this
module; the demo recomputes the valuation table live,
rebuilds the sample-0 divisors live, re-runs the j = 1
push and pairing live, re-runs the c-invariance rebuild
live, and asserts the staged values match. The demo
never re-runs the full 8-step, 3-sample staging.

MEASURED OUTCOME (every figure below is recomputed live
by the demo except the staged 8-step runs, which the
demo re-verifies in the j = 1 row and asserts in full).

- VALUATION TABLE. For both t1 classes, v_7(#J(Fp^k))
  is 1 for k = 1, 2, 3, 4, first reaches 2 at k = 6, and
  reaches 4 at k = 48. v_3 and v_5 are 0 through k = 6
  and first reach 2 at k = 8 (v_3 reaches 10 at k = 24).
  v_11 is 1 at every k from 1 to 48. v_41 is 0 through
  k = 6 and 1 from k = 8 on. So Fp6 is the first field
  where J[7] can have rank 2, and Fp8 the first for
  J[3] and J[5]; 11-torsion is cyclic wherever it is
  defined in this range.
- 7-TORSION SURVIVES THE WHOLE CHAIN. In all 3 samples
  and all 8 steps, the pushed divisors are non-identity
  Kummer points on the destination surface, recover to
  divisors with [7]D = 0 and D nonzero, and need no Fp4
  coefficients (0 of 48 recovered divisors need Fp4,
  unlike the 2-torsion chains of Round 166 where about
  half did). This is the sharp contrast with 2-torsion,
  which dies at steps 1, 4, 7, 8: the (2,2)-isogeny is
  an isomorphism on 7-torsion, as theory says, and the
  fitted Q maps act as that isomorphism on 7-torsion.
- THE PAIRING IS IDENTICALLY TRIVIAL ON Fp2-RATIONAL
  7-TORSION. e_7(P, Q) = 1 on C0 in all 3 samples, e_7
  = 1 at all 24 pushed steps (measured order 1), and
  e_7 = 1 on all 12 Fp2-rational pairs of stage C. The
  adjunction prediction e(P, [4^j] Q) is also 1 at every
  step, so all 24 rows match up to inverse, but the
  match is vacuous: both sides are 1. The reason is
  measured, not assumed: v_7(#J(Fp2)) = 1, so J[7](Fp2)
  is cyclic of order 7, and an alternating pairing on
  a cyclic group is identically 1. The adjunction
  comparison on odd torsion therefore carries no
  information at any field where the torsion is cyclic.
- c-INVARIANCE HOLDS EXACTLY. Rebuilding from
  (1, 127) reproduces the roots, the 47-node chain, the
  same exact-order-7 divisors with the same seeds, and
  the pushed Kummer points at all 8 steps in all 3
  samples (up to projective scaling).

VERDICT: THE EXACT SCALARS ARE STILL NOT RECOVERED.
The recovered secret stays (1, 127) = 173 * (37, 91)
mod 256. The odd-torsion route fails at a precise,
measured obstruction with two parts:

- The pairing cannot be non-trivial where the lab can
  compute it. A non-trivial e_7 needs two independent
  Fp^k-rational 7-torsion points, which needs
  v_7(#J(Fp^k)) >= 2, first true at k = 6, and needs
  mu_7 in the field, also first true at k = 6 (the
  order of p mod 7 is 6). The lab's pairing machinery
  tops out at Fp4 (Rounds 165 and 166), so the first
  field where e_7 could be non-trivial, Fp6, is out of
  reach of the shipped machinery. The same holds for
  e_3 and e_5, first non-trivial at Fp8.
- Even a non-trivial odd-torsion pairing value could
  not carry the scalar. Every quantity in this
  experiment, the divisors, the pushed points, the
  pairing values, is built from the chain alone, and
  the chain is c-invariant: rebuilding from (1, 127)
  reproduces all of it exactly. A chain invariant that
  varied with c would be needed, and no chain quantity
  measured in Rounds 162 to 167 varies with c.

OPEN ITEMS. The most promising candidate for the next
round is Fp6 arithmetic with an Fp6 Miller pairing e_7:
v_7(#J(Fp6)) = 2 and mu_7 is contained in Fp6, so a
non-trivial e_7 pairing on Fp6-rational 7-torsion is
possible there, and the adjunction prediction
e(Phi_j(P), Phi_j(Q)) = e(P, [4^j] Q) would be a
non-vacuous test for the first time. That needs an Fp6
field, Cantor arithmetic, Kummer recovery, and a Miller
pairing over Fp6, none of which exists in the lab yet.
A second candidate is the Fp8 3-torsion and 5-torsion
(v_3 = v_5 = 2 at k = 8), further out. Neither candidate
escapes the c-invariance obstruction, so either would
still need a quantity outside the chain to recover the
scalar; the honest expectation for both is another
negative result with a sharper obstruction.

Deterministic: SIDH setup seed 62207, divisor seeds
16701 (Fp), 16704 (Fp2), Miller seeds 16702 (Fp2) and
16703 (Fp4). The demo runs live in about 10 s; the
full staging took 28.8 s.
"""
import json
import os
import random
import time

from platforms.signature_forensics.sidh_class_group_mumford import (
    _quintic_model, _rand_divisor, _setup_sidh, sextic_coeffs)
from platforms.signature_forensics.sidh_exact_scalar import (
    _cantor_is_zero, _cantor_mul)
from platforms.signature_forensics.sidh_richelot import (
    P, ZERO, ONE, _f2mul, _f2inv)
from platforms.signature_forensics.sidh_richelot_chain import (
    _find_bracket_chain)
from platforms.signature_forensics.sidh_richelot_composed import (
    load_staged_data, _apply_quad, _projective_equal)
from platforms.signature_forensics.round_165.sidh_richelot_direct_lift_miller import (
    _weil_genus2)
from platforms.signature_forensics.sidh_richelot_scalar import (
    _setup_sidh_variant)
from platforms.signature_forensics.sidh_richelot_scalar_twist import (
    _rand_fp_divisor, _divisor_to_kummer)
from platforms.signature_forensics.round_166.sidh_richelot_fp4_lift import (
    _q_embed_poly, _q_embed_kummer, _q_kummer_to_mumford,
    _q_cantor_check, _q_weil_genus2, _q_cantor_mul,
    _q_cantor_is_zero, _f4, _f4_is_in_fp2,
    _f4div, _f4mul, F4ZERO, F4ONE)

# Round 161 B2: the recovered secret (1, 127) is the true
# secret (37, 91) times the odd scalar c = 173 mod 256.
TRUE_SECRET = (37, 91)
RECOVERED_SECRET = (1, 127)
SCALAR_C = 173
TORSION_ORDER = 256
N0 = 3872278144
N1 = 3867301504
T2_VALUE = 78974
IDENT_NODE = (ZERO, ZERO, ZERO, ONE)
CHAIN_NODES = 47
SEED_BUILD = 16701
SEED_MILLER = 16702
SEED_MILLER4 = 16703
PRIMES = (3, 5, 7, 11, 41)
K_VALUES = (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48)
JMAX = 8

RESULTS_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "sidh_richelot_scalar_newidea_staged.json")


# ------------------------------------------------------------------
# integer helpers: Frobenius power sums and #J(Fp^k)
# ------------------------------------------------------------------

def _val(n, l):
    v = 0
    while n % l == 0:
        n //= l
        v += 1
    return v


def _power_sums(a1, a2, kmax):
    e1, e2, e3, e4 = a1, a2, a1 * P, P * P
    s = {0: 4, 1: e1}
    s[2] = e1 * s[1] - 2 * e2
    s[3] = e1 * s[2] - e2 * s[1] + 3 * e3
    for j in range(4, kmax + 1):
        s[j] = (e1 * s[j - 1] - e2 * s[j - 2]
                + e3 * s[j - 3] - e4 * s[j - 4])
    return s


def _count_fp_k(a1, a2, k, s):
    sk = s[k]
    s2k = s[2 * k]
    assert (sk * sk - s2k) % 2 == 0
    return (P ** (2 * k) + 1 - sk * (P ** k + 1)
            + (sk * sk - s2k) // 2)


def _valuation_table_live():
    """Odd-prime valuations of #J(Fp^k) for both t1
    classes, recomputed live by Newton identities."""
    out = {"k_values": list(K_VALUES),
           "primes": list(PRIMES), "classes": {}}
    for a1, n_fp in ((-40, N0), (40, N1)):
        s = _power_sums(a1, T2_VALUE, 2 * max(K_VALUES))
        rows = []
        for k in K_VALUES:
            n = _count_fp_k(a1, T2_VALUE, k, s)
            if k == 1:
                assert n == n_fp
            if k == 2:
                assert n == N0 * N1
            rows.append({
                "k": k,
                "jacobian_order_fp_k": n,
                "valuations": {str(l): _val(n, l)
                               for l in PRIMES},
            })
        out["classes"][str(a1)] = rows
    return out


# ------------------------------------------------------------------
# 7-torsion helpers
# ------------------------------------------------------------------

def _order7_f2(v):
    if v == ONE:
        return 1
    cur = ONE
    for _ in range(7):
        cur = _f2mul(cur, v)
    return 7 if cur == ONE else None


def _order7_f4(v):
    if v == F4ONE:
        return 1
    cur = F4ONE
    for _ in range(7):
        cur = _f4mul(cur, v)
    return 7 if cur == F4ONE else None


def _exact_order7_fp(h, rng):
    """Exact-order-7 Fp-rational divisor by cofactor
    multiplication [N/7] * random, N = #J(C0)(Fp)."""
    cof = N0 // 7
    for _ in range(200):
        D = _cantor_mul(h, cof, _rand_fp_divisor(h, rng))
        if _cantor_is_zero(D):
            continue
        if _cantor_is_zero(_cantor_mul(h, 7, D)):
            return D
    return None


def _f4_proj_equal(a, b):
    """Projective equality of two Fp4 Kummer points."""
    idx = None
    for i in range(4):
        if a[i] != F4ZERO:
            idx = i
            break
    if idx is None:
        return all(c == F4ZERO for c in b)
    if b[idx] == F4ZERO:
        return False
    lam = _f4div(b[idx], a[idx])
    return all(_f4mul(lam, a[i]) == b[i] for i in range(4))


# ------------------------------------------------------------------
# demo
# ------------------------------------------------------------------

def sidh_richelot_scalar_newidea_demo() -> dict:
    t0 = time.time()
    with open(RESULTS_PATH) as fh:
        staged = json.load(fh)
    assert staged["module"] == "sidh_richelot_scalar_newidea"
    assert staged["round"] == 167
    assert staged["p"] == P
    assert staged["jacobian_order_fp_c0"] == N0
    assert staged["jacobian_order_fp_c1"] == N1
    assert staged["t2"] == T2_VALUE

    # ---- valuation table, recomputed live. ----
    table_live = _valuation_table_live()
    assert table_live == staged["valuation_table"]
    v7 = {str(a1): {r["k"]: r["valuations"]["7"]
                    for r in rows}
          for a1, rows in table_live["classes"].items()}
    first_rank2_7 = min(k for k in K_VALUES
                        if v7["-40"][k] >= 2)
    first_rank2_3 = min(k for k in K_VALUES
                        if table_live["classes"]["-40"][
                            K_VALUES.index(k)][
                            "valuations"]["3"] >= 2)
    first_rank2_5 = min(k for k in K_VALUES
                        if table_live["classes"]["-40"][
                            K_VALUES.index(k)][
                            "valuations"]["5"] >= 2)
    v11_max = max(r["valuations"]["11"]
                  for rows in table_live["classes"].values()
                  for r in rows)

    # ---- staged 8-step push-forward, asserted in full. ----
    push = staged["pushforward_7torsion"]
    assert len(push["samples"]) == 3
    steps_ok = 0
    needs_fp4_total = 0
    for s in push["samples"]:
        assert s["e7_on_c0"] == [1, 0]
        assert s["e7_on_c0_order"] == 1
        assert len(s["steps"]) == JMAX
        for r in s["steps"]:
            assert r["on_surface"] is True
            assert r["non_identity"] is True
            assert r["recovered"] is True
            assert r["seven_torsion_p"] is True
            assert r["seven_torsion_q"] is True
            assert r["nonzero"] is True
            assert r["measured"] == [1, 0]
            assert r["measured_in_fp2"] is True
            assert r["measured_order"] == 1
            assert r["predicted"] == [1, 0]
            assert r["predicted_order"] == 1
            assert r["match_up_to_inverse"] is True
            needs_fp4_total += 1 if r["needs_fp4"] else 0
            steps_ok += 1
    assert steps_ok == 24
    assert needs_fp4_total == 0

    # ---- staged Fp2 pairing check. ----
    fp2_stage = staged["fp2_pairing_7torsion"]
    assert fp2_stage["pairs"] == 12
    assert fp2_stage["all_one"] is True
    assert all(v == [1, 0] for v in fp2_stage["values"])
    assert all(o == 1 for o in fp2_stage["orders"])

    # ---- live: rebuild sample-0 divisors, e_7 on C0,
    # one push step with Fp4 recovery and e_7 on C1. ----
    rng, _, _, public = _setup_sidh()
    roots0 = public["roots0"]
    chain, roots_list, nodes = _find_bracket_chain(roots0)
    assert nodes == CHAIN_NODES
    composed = load_staged_data()
    assert len(composed["curves"]) == 9
    assert len(composed["steps"]) == 8
    h0, _ = _quintic_model(roots0)
    f0 = sextic_coeffs(roots0)
    r6_0 = roots0[5]
    rng_b = random.Random(SEED_BUILD)
    Pv = _exact_order7_fp(h0, rng_b)
    Qv = _exact_order7_fp(h0, rng_b)
    assert Pv is not None and Qv is not None
    assert _cantor_is_zero(_cantor_mul(h0, 7, Pv))
    assert _cantor_is_zero(_cantor_mul(h0, 7, Qv))
    assert not _cantor_is_zero(Pv)
    assert not _cantor_is_zero(Qv)
    rng_m = random.Random(SEED_MILLER)
    e0, how0 = _weil_genus2(h0, 7, Pv, Qv, rng_m)
    assert e0 is not None
    assert e0 == ONE
    assert _order7_f2(e0) == 1
    assert e0 == tuple(push["samples"][0]["e7_on_c0"])
    # Adjunction prediction at j = 1: e(P, [4] Q).
    Q4 = _cantor_mul(h0, 4, Qv)
    pred1, _ = _weil_genus2(h0, 7, Pv, Q4, rng_m)
    assert pred1 is not None
    assert pred1 == ONE
    assert pred1 == tuple(
        push["samples"][0]["predictions_on_c0"]["1"])
    # Push one step.
    kP = _divisor_to_kummer(f0, r6_0, Pv)
    kQ = _divisor_to_kummer(f0, r6_0, Qv)
    assert kP is not None and kQ is not None
    pt_p = _apply_quad(composed["steps"][0]["Q_fwd"], kP)
    pt_q = _apply_quad(composed["steps"][0]["Q_fwd"], kQ)
    assert pt_p is not None and pt_q is not None
    assert not _projective_equal(pt_p, IDENT_NODE)
    assert not _projective_equal(pt_q, IDENT_NODE)
    h1, _ = _quintic_model(roots_list[1])
    f1 = sextic_coeffs(roots_list[1])
    h4 = _q_embed_poly(h1)
    f4 = _q_embed_poly(f1)
    roots4 = [_f4(r) for r in roots_list[1]]
    rec_p = _q_kummer_to_mumford(f4, roots4,
                                 _q_embed_kummer(pt_p))
    rec_q = _q_kummer_to_mumford(f4, roots4,
                                 _q_embed_kummer(pt_q))
    assert rec_p and rec_q
    Dp = rec_p[0]
    Dq = rec_q[0]
    _q_cantor_check(h4, Dp)
    _q_cantor_check(h4, Dq)
    assert _q_cantor_is_zero(_q_cantor_mul(h4, 7, Dp))
    assert _q_cantor_is_zero(_q_cantor_mul(h4, 7, Dq))
    assert not _q_cantor_is_zero(Dp)
    assert not _q_cantor_is_zero(Dq)
    rng_m4 = random.Random(SEED_MILLER4)
    e1, how1 = _q_weil_genus2(h4, 7, Dp, Dq, rng_m4)
    assert e1 is not None
    assert _f4_is_in_fp2(e1)
    assert e1[0] == ONE
    assert _order7_f4(e1) == 1
    row1 = push["samples"][0]["steps"][0]
    assert e1[0] == tuple(row1["measured"])
    assert pred1 == tuple(row1["predicted"])
    # Live pushed point matches the staged one up to
    # projective scaling.
    staged_pt_p = [(tuple(c[0]), tuple(c[1]))
                   for c in push["samples"][0][
                       "pushed_points"][0]["pt_p"]]
    staged_pt_q = [(tuple(c[0]), tuple(c[1]))
                   for c in push["samples"][0][
                       "pushed_points"][0]["pt_q"]]
    live_pt_p4 = tuple(_f4(c) for c in pt_p)
    live_pt_q4 = tuple(_f4(c) for c in pt_q)
    assert _f4_proj_equal(staged_pt_p, live_pt_p4)
    assert _f4_proj_equal(staged_pt_q, live_pt_q4)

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
    rng_b_r = random.Random(SEED_BUILD)
    Pv_r = _exact_order7_fp(h0_r, rng_b_r)
    Qv_r = _exact_order7_fp(h0_r, rng_b_r)
    assert Pv_r == Pv
    assert Qv_r == Qv
    kP_r = _divisor_to_kummer(f0_r, r6_r, Pv_r)
    kQ_r = _divisor_to_kummer(f0_r, r6_r, Qv_r)
    pt_p_r = _apply_quad(composed["steps"][0]["Q_fwd"], kP_r)
    pt_q_r = _apply_quad(composed["steps"][0]["Q_fwd"], kQ_r)
    assert _projective_equal(pt_p_r, pt_p)
    assert _projective_equal(pt_q_r, pt_q)
    c_inv = staged["c_invariance"]
    assert c_inv["roots_match"] is True
    assert c_inv["chain_nodes"] == CHAIN_NODES
    assert c_inv["all_match"] is True
    assert c_inv["pushed_points_match_per_sample"] == [
        True, True, True]

    conclusion = (
        "Exact scalars NOT recovered: the recovered secret "
        "stays (1, 127) = 173 * (37, 91) mod 256. The "
        "odd-torsion route is measured instead: exact-order-7 "
        "divisors survive all 8 chain steps in all 3 samples "
        "(24/24 steps non-identity, recovered, [7]D = 0, "
        "0 of 48 recovered divisors needing Fp4), the sharp "
        "contrast with 2-torsion, which dies at steps 1, 4, "
        "7, 8. But e_7 is identically 1 on every Fp2-rational "
        "pair measured (3 samples on C0, 24 pushed steps, 12 "
        "Fp2 pairs), so the adjunction comparison "
        "e(Phi_j(P), Phi_j(Q)) = e(P, [4^j] Q) matches 24/24 "
        "only vacuously, both sides 1. The obstruction is "
        "measured: v_7(#J(Fp2)) = 1, so J[7](Fp2) is cyclic "
        "and an alternating pairing on it is trivial; the "
        "first field where v_7 reaches 2 is Fp6 (v_7 = 2 at "
        "k = 6, 4 at k = 48), which is outside the lab's Fp4 "
        "pairing machinery, and 3- and 5-torsion first reach "
        "rank 2 only at Fp8. Even there, no scalar could "
        "follow: rebuilding from (1, 127) reproduces the "
        "same divisors and pushed points at all 8 steps in "
        "all 3 samples, so every odd-torsion quantity is "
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
        "idea": ("odd-torsion push-forward: exact-order-7 "
                 "divisors through the 8-step Richelot chain "
                 "with the genus-2 Miller pairing e_7, "
                 "testing e(Phi_j(P), Phi_j(Q)) = "
                 "e(P, [4^j] Q)"),
        "chain_nodes": nodes,
        "valuation_table": table_live,
        "first_k_with_v7_at_least_2": first_rank2_7,
        "first_k_with_v3_at_least_2": first_rank2_3,
        "first_k_with_v5_at_least_2": first_rank2_5,
        "max_v11_over_k_1_to_48": v11_max,
        "pushforward_samples": len(push["samples"]),
        "pushforward_steps_checked": steps_ok,
        "pushforward_steps_survived": steps_ok,
        "pushforward_recovered_needing_fp4": needs_fp4_total,
        "e7_on_c0_live": [e0[0], e0[1]],
        "e7_on_c0_live_order": _order7_f2(e0),
        "e7_on_c0_eval_modes": list(how0),
        "adjunction_prediction_j1_live": [pred1[0], pred1[1]],
        "e7_on_c1_live": [e1[0][0], e1[0][1]],
        "e7_on_c1_live_order": _order7_f4(e1),
        "e7_on_c1_live_eval_modes": list(how1),
        "fp2_pairing_pairs": fp2_stage["pairs"],
        "fp2_pairing_all_one": fp2_stage["all_one"],
        "c_invariance": {
            "roots_match": True,
            "chain_nodes": nodes_r,
            "sample0_divisors_match": True,
            "sample0_pushed_step1_points_match": True,
            "staged_all_samples_match": c_inv["all_match"],
        },
        "staging_seconds": push["seconds"],
        "conclusion": conclusion,
        "total_seconds": round(time.time() - t0, 1),
    }
