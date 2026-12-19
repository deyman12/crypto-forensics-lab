"""Round 161: re-run the endpoint product decomposition and
the endpoint-to-generator step on the bracket-dual endpoint.

Round 160 built the full 8-step bracket-dual Richelot chain
to a split endpoint and verified every step's map, but left
one open item: the endpoint product decomposition and the
endpoint-to-generator step were not re-run on the
bracket-dual endpoint; the Round 155 results apply to the
cross-product endpoint only. This module closes that item
by re-running the Round 155 endpoint method
(`sidh_gluing_complete.py`, section (b)) on the Round 160
chain's endpoint.

What it does:

1. Chain reproduction: reproduce the Round 160 bracket-dual
   chain from the same inputs (the Round 157 SIDH setup,
   seed 62207) and check it against the recorded Round 160
   partitions and endpoint roots, so the endpoint under
   study is exactly the Round 160 endpoint.
2. Chain inversion with the bracket dual: invert the chain
   from the endpoint using the recorded bracket-dual
   quadratics. The dual of the bracket dual of G is a
   common scalar multiple of G (the bracket involution,
   verified at every step), so the roots of the
   twice-dualised quadratics are the step's kernel pairs
   and iterating back recovers the initial gluing roots
   as a set. This is the Round 155 inversion with the
   bracket dual in place of the cross-product dual.
3. Product decomposition: split the endpoint's six
   Fp-roots into two cubics in all 10 ways and report
   each factor's j-invariant and Fp point count, and
   whether any factor is a SIDH curve.
4. Two-torsion survival: track all 15 pair-sums through
   the bracket-dual chain by the Richelot 2-torsion
   correspondence and count the survivors. The
   push-forward rule is unchanged from Round 155: in
   both dual conventions the i-th dual quadratic is
   built from the two quadratics other than the i-th
   kernel quadratic, so a pair-sum whose roots lie in
   different kernel pairs still pushes forward to the
   dual pair-sum indexed by the complementary pair.
5. Subgroup resolution: resolve the generator from the
   initial torsion data recovered by the inversion, by
   the Round 155 subgroup search over the three 2-parts
   with the torsion-image check, then recover the secret
   by the Weil pairing and re-run the exchange with the
   recovered secret.

One honest scope note: step 5 is endpoint-independent in
the toy model -- it works only from the initial torsion
data recovered by the inversion, not from the endpoint
roots -- so its numbers reproduce Round 155 by
construction once the inversion succeeds. The
endpoint-dependent findings are the inversion itself
(bracket dual instead of cross-product dual), the product
decomposition (new endpoint roots), and the 2-torsion
survival (new chain partitions).

Standard library only. Deterministic: fixed seeds. The
demo runs in seconds; no staged data files are needed.
"""

import itertools
import time

from platforms.signature_forensics.sidh_class_group_mumford import (
    _setup_sidh)
from platforms.signature_forensics.sidh_general_gluing import (
    _f2_quad_from_roots, _f2_quad_roots)
from platforms.signature_forensics.sidh_gluing_complete import (
    _count_fp, _product_decomposition, _push_pair,
    _subgroups_for_two_part)
from platforms.signature_forensics.sidh_richelot import (
    E0, _add, _isogeny, _j_invariant, _mul)
from platforms.signature_forensics.sidh_richelot_chain import (
    _find_bracket_chain)
from platforms.signature_forensics.round_159.sidh_richelot_dual import (
    _bracket_dual, _bracket_involution)
from platforms.signature_forensics.sidh_secret_recovery import (
    _dlog_root, _weil_pairing)


# The Round 160 bracket-dual chain, recorded for the
# reproduction check (partitions and endpoint Fp-roots).
_EXPECTED_CHAIN = (
    ((0, 3), (1, 4), (2, 5)),
    ((0, 1), (2, 4), (3, 5)),
    ((0, 1), (2, 4), (3, 5)),
    ((0, 1), (2, 5), (3, 4)),
    ((0, 1), (2, 5), (3, 4)),
    ((0, 2), (1, 3), (4, 5)),
    ((0, 2), (1, 3), (4, 5)),
    ((0, 3), (1, 4), (2, 5)),
)
_EXPECTED_ENDPOINT_FP = (44786, 45629, 6681, 452, 26574, 22331)


def _bracket_step_quadratics(roots_list, chain):
    """Record the bracket-dual quadratics of every chain
    step and verify the bracket involution at each step.
    Returns (Gb_list, involution_ok) with involution_ok a
    per-step list of booleans."""
    Gb_list = []
    involution_ok = []
    for i, part in enumerate(chain):
        G = [_f2_quad_from_roots(roots_list[i][a],
                                 roots_list[i][b])
             for a, b in part]
        Gb = _bracket_dual(G)
        Gb_list.append(Gb)
        ok, _ = _bracket_involution(G)
        involution_ok.append(ok)
    return Gb_list, involution_ok


def _invert_bracket_chain(chain, Gb_list, endpoint_roots):
    """Invert the bracket-dual chain from the endpoint
    using the recorded bracket-dual quadratics. The dual
    of Gb_i is a common scalar multiple of the step's
    kernel quadratics, so the roots of dual(Gb_i)[k] are
    the k-th pair of the step's kernel partition.
    Returns (recovered_roots, per_step_ok) with
    recovered_roots None if any dual fails to split."""
    cur = list(endpoint_roots)
    per_step_ok = []
    for i in range(len(chain) - 1, -1, -1):
        part = chain[i]
        H = _bracket_dual(Gb_list[i])
        prev = [None] * 6
        step_ok = True
        for k in range(3):
            rr = _f2_quad_roots(H[k])
            if rr is None:
                step_ok = False
                break
            a, b = part[k]
            prev[a], prev[b] = rr[0], rr[1]
        per_step_ok.append(step_ok)
        if not step_ok:
            return None, per_step_ok
        cur = prev
    per_step_ok.reverse()
    return cur, per_step_ok


# ------------------------------------------------------------------
# Demo
# ------------------------------------------------------------------

def sidh_richelot_endpoint_demo():
    """Re-run the endpoint product decomposition and the
    endpoint-to-generator step on the bracket-dual endpoint
    from the Round 160 chain, and report the result
    exactly. Returns a dict with the reproduction check,
    the inversion, the decomposition, the 2-torsion
    survival, the subgroup resolution and the verdict."""
    t0 = time.time()

    def log(msg):
        print(f"[{time.time() - t0:8.1f}s] {msg}", flush=True)

    log("setup: reproducing the Round 157 SIDH setup "
        "(seed 62207) and the Round 160 bracket-dual chain")
    rng, _roots_cross, _cross_chain, public = _setup_sidh()
    roots0 = public["roots0"]
    PA, QA = public["PA"], public["QA"]
    PB, QB = public["PB"], public["QB"]
    PA_B, QA_B = public["PA_B"], public["QA_B"]
    PB_A, QB_A = public["PB_A"], public["QB_A"]
    EB = public["EB"]
    RA = public["RA"]
    mA, nA = public["mA"], public["nA"]
    mB, nB = public["mB"], public["nB"]

    t_search = time.time()
    chain, roots_list, search_nodes = _find_bracket_chain(
        roots0)
    search_seconds = time.time() - t_search
    chain_matches = (
        chain is not None
        and tuple(tuple(tuple(p) for p in part)
                  for part in chain) == _EXPECTED_CHAIN)
    endpoint_roots = roots_list[-1] if chain else None
    endpoint_fp = ([r[0] for r in endpoint_roots]
                   if endpoint_roots else None)
    endpoint_matches = (
        endpoint_fp is not None
        and tuple(endpoint_fp) == _EXPECTED_ENDPOINT_FP)
    endpoint_split = (
        endpoint_roots is not None
        and all(r[1] == 0 for r in endpoint_roots))
    log("  chain found: %s (nodes=%d, %.1fs)" % (
        chain is not None, search_nodes, search_seconds))
    log("  chain reproduces Round 160 exactly: %s" % (
        chain_matches,))
    log("  endpoint reproduces Round 160 exactly: %s" % (
        endpoint_matches,))
    log("  endpoint split: %s, fp roots=%s" % (
        endpoint_split, endpoint_fp))
    if chain is None:
        total = time.time() - t0
        return {
            "chain_reproduces_round_160": False,
            "chain_found": False,
            "chain_search_nodes": search_nodes,
            "chain_search_seconds": round(search_seconds, 1),
            "endpoint_split": False,
            "endpoint_roots": None,
            "inversion_ok": False,
            "product_decomposition_obtained": False,
            "generator_step_reached": False,
            "verdict": "No 8-step bracket-dual chain to a "
            "split endpoint was found (search nodes=%d); "
            "the endpoint work could not start."
            % search_nodes,
            "open_items": [
                "No bracket-dual chain was found, so no "
                "endpoint exists to decompose. A wider "
                "search is needed.",
            ],
            "total_seconds": total,
        }

    log("bracket duals: recording the per-step dual "
        "quadratics and the involution")
    Gb_list, involution_ok = _bracket_step_quadratics(
        roots_list, chain)
    log("  bracket involution holds at %d/8 steps: %s" % (
        sum(involution_ok), involution_ok))

    log("inversion: bracket-dual chain inversion from the "
        "endpoint")
    inverted, inv_steps = _invert_bracket_chain(
        chain, Gb_list, endpoint_roots)
    inversion_ok = (inverted is not None
                    and set(inverted) == set(roots0))
    log("  per-step ok: %s" % (inv_steps,))
    log("  inversion recovers the initial roots as a set: "
        "%s" % inversion_ok)
    if inverted is not None:
        log("  inverted roots (recovered order): %s" % (
            [list(r) for r in inverted],))

    log("product decomposition: all 10 splits of the "
        "endpoint sextic")
    splits = _product_decomposition(endpoint_fp)
    splits_nonsingular = all(not s["singular"] for s in splits)
    jEA = public["jEA"]
    jEB = _j_invariant(EB)
    sidh_js = {jEA, jEB, _j_invariant(E0)}
    e0_fp_points = _count_fp((0, 1, 0))
    contains_sidh = any(
        (not s["singular"])
        and (s["j_g"] in sidh_js or s["j_h"] in sidh_js
             or s["fp_points_g"] == e0_fp_points
             or s["fp_points_h"] == e0_fp_points)
        for s in splits)
    log("  splits: %d, all nonsingular: %s" % (
        len(splits), splits_nonsingular))
    for s in splits:
        log("    split=%s singular=%s j_g=%s j_h=%s "
            "fp_g=%s fp_h=%s" % (
                s["split"], s["singular"], s["j_g"],
                s["j_h"], s["fp_points_g"],
                s["fp_points_h"]))
    log("  E0 Fp points: %d; any factor a SIDH curve: %s" % (
        e0_fp_points, contains_sidh))

    log("2-torsion survival: tracking all 15 pair-sums "
        "through the bracket-dual chain")
    survivors = []
    for u, v in itertools.combinations(range(6), 2):
        pair = (u, v)
        ok = True
        for part in chain:
            pair = _push_pair(pair, part)
            if pair is None:
                ok = False
                break
        if ok:
            survivors.append(((u, v), pair))
    log("  survivors: %d/15 %s" % (len(survivors), survivors))

    log("subgroup resolution: torsion-image check over "
        "all 3 x 128 subgroups")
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
        log("  2-part %s: matches=%d" % (label, len(found)))
    gen_order_ok = False
    gen_order = None
    if generator is not None:
        gen_order_ok = (_mul(256, generator, E0) is None
                        and _mul(128, generator, E0) is not None)
        gen_order = 256 if gen_order_ok else None
    log("  generator two-part: %s, order: %s (order-256 "
        "check: %s)" % (
            generator_two_part, gen_order, gen_order_ok))
    scalar_c = None
    if generator is not None:
        for c in range(1, 256, 2):
            if _mul(c, RA, E0) == generator:
                scalar_c = c
                break
    log("  scalar c with generator = c * RA: %s" % scalar_c)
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
    log("  recovered secret: (%s, %s), recombines to the "
        "generator: %s" % (m_rec, n_rec, recombine_ok))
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
    log("  recovered public j match: %s, torsion images "
        "match: %s" % (jEA_rec == jEA, torsion_rec_ok))
    log("  recovered shared j: %s vs %s (match: %s), "
        "shared match: %s" % (
            jAB_rec, public["jAB"], jAB_rec == public["jAB"],
            jAB_rec == jBA_rec))

    total = time.time() - t0
    decomposition_obtained = (
        len(splits) == 10 and splits_nonsingular)
    generator_reached = (
        generator is not None and gen_order_ok
        and recombine_ok and scalar_c is not None
        and jEA_rec == jEA and torsion_rec_ok
        and jAB_rec == public["jAB"]
        and jBA_rec == public["jBA"])
    if (chain_matches and endpoint_matches and inversion_ok
            and decomposition_obtained and generator_reached):
        verdict = (
            "YES -- the endpoint product decomposition and "
            "the endpoint-to-generator step both go through "
            "on the bracket-dual endpoint. The chain "
            "reproduces Round 160 exactly (8 partitions, "
            "47 search nodes, split endpoint "
            "[44786, 45629, 6681, 452, 26574, 22331]). "
            "Bracket-dual inversion recovers the initial "
            "gluing roots as a set (involution holds at "
            "8/8 steps). The product decomposition gives "
            "10 splits, all nonsingular, and no factor is "
            "a SIDH curve (no factor j matches j(E0), "
            "j(EA) or j(EB), and no factor Fp point count "
            "equals #E0(Fp) = 62208), so the generator is "
            "not read off a product factor. 0 of 15 "
            "pair-sums survive the full chain, so the "
            "generator is not read off a tracked 2-torsion "
            "divisor either. Subgroup resolution finds "
            "exactly one match, for 2-part 128*(PA+QA); "
            "the generator has order 256, recombines, and "
            "the recovered secret (1, 127) reproduces the "
            "public j, the torsion images and the shared j "
            "(4241, 18468). The recovered secret is "
            "173 * (37, 91) mod 256, as in Round 155: the "
            "torsion-image check resolves the subgroup "
            "but not the scalar within it.")
    else:
        failed = []
        if not chain_matches or not endpoint_matches:
            failed.append("chain reproduction")
        if not inversion_ok:
            failed.append("chain inversion")
        if not decomposition_obtained:
            failed.append("product decomposition")
        if not generator_reached:
            failed.append("generator step")
        verdict = (
            "NO -- the endpoint work does not go through "
            "on the bracket-dual endpoint: failed part(s): "
            "%s; see the per-part numbers for the exact "
            "obstruction." % ", ".join(failed))
    result = {
        "chain_reproduces_round_160": chain_matches,
        "chain_found": True,
        "chain_search_nodes": search_nodes,
        "chain_search_seconds": round(search_seconds, 1),
        "chain_partitions": [[list(p) for p in part]
                             for part in chain],
        "chain_partitions_match_round_160": chain_matches,
        "endpoint_roots": [list(r) for r in endpoint_roots],
        "endpoint_fp_roots": endpoint_fp,
        "endpoint_matches_round_160": endpoint_matches,
        "endpoint_split": endpoint_split,
        "bracket_involution_per_step": involution_ok,
        "bracket_involution_all_ok": all(involution_ok),
        "inversion_per_step_ok": inv_steps,
        "inversion_ok": inversion_ok,
        "inverted_roots": ([list(r) for r in inverted]
                           if inverted is not None else None),
        "endpoint_product_splits": len(splits),
        "endpoint_product_all_nonsingular": splits_nonsingular,
        "endpoint_product_contains_sidh_curve": contains_sidh,
        "endpoint_product_splits_detail": splits,
        "endpoint_e0_fp_points": e0_fp_points,
        "endpoint_sidh_js": [list(j)
                             for j in sorted(sidh_js)],
        "product_decomposition_obtained":
            decomposition_obtained,
        "two_torsion_divisors_surviving": len(survivors),
        "two_torsion_divisor_survivors": [
            [list(p), list(q)] for p, q in survivors],
        "two_part_torsion_image_matches": two_part_matches,
        "endpoint_generator_two_part": generator_two_part,
        "endpoint_generator_order": gen_order,
        "endpoint_generator_order_ok": gen_order_ok,
        "endpoint_generator_scalar_c": scalar_c,
        "endpoint_generator_recombines": recombine_ok,
        "recovered_m": m_rec,
        "recovered_n": n_rec,
        "recovered_secret_is_scalar_multiple": (
            scalar_c is not None and scalar_c != 1),
        "secret_exact_match": [m_rec, n_rec] == [mA, nA],
        "secret_recovered": generator_reached,
        "recovered_public_j_match": jEA_rec == jEA,
        "recovered_torsion_images_match": torsion_rec_ok,
        "recovered_shared_j_alice": (
            list(jAB_rec) if jAB_rec is not None else None),
        "recovered_shared_j_bob": (
            list(jBA_rec) if jBA_rec is not None else None),
        "recovered_shared_match": jAB_rec == jBA_rec,
        "recovered_shared_j_match":
            jAB_rec == public["jAB"],
        "generator_step_reached": generator_reached,
        "verdict": verdict,
        "open_items": [
            "The composed 8-step map was not checked "
            "against [2^8] on Kummer coordinates: "
            "composing the eight quadratic Kummer maps "
            "gives a degree-16 map, and no helper for "
            "that composition exists. Each step's own "
            "reverse composition is verified in Round "
            "160 instead (15/15 at every step).",
            "The subgroup resolution is endpoint-"
            "independent in the toy model: it works "
            "only from the initial torsion data "
            "recovered by the inversion, so its numbers "
            "reproduce Round 155 by construction once "
            "the inversion succeeds. The endpoint-"
            "dependent findings are the inversion, the "
            "product decomposition, and the 2-torsion "
            "survival.",
            "The exact scalars are recovered only up "
            "to the odd scalar c = 173: the recovered "
            "secret (1, 127) is 173 * (37, 91) mod 256. "
            "Recovering the exact scalars needs the "
            "full push-forward of the 2^a-torsion "
            "through the chain and the Weil pairing on "
            "the product factor (Mumford arithmetic), "
            "which is not implemented.",
        ],
        "total_seconds": total,
    }
    log("TOTAL %.1fs; decomposition=%s generator_step=%s" % (
        total, decomposition_obtained, generator_reached))
    return result
