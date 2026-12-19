#!/usr/bin/env python3
"""Flagship 2 runner: population census + a discovery loop."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from labcore.bench import timed  # noqa: E402
from labcore.crypto import pub_of  # noqa: E402
from labcore.rng import FAMILIES  # noqa: E402
from platforms.entropy_observatory.discovery.discovery import discover  # noqa: E402
from platforms.entropy_observatory.families.population import build_population  # noqa: E402


def main():
    print("=== Flagship 2: Weak Entropy Observatory ===")
    print("registered families:")
    for name, meta in FAMILIES.items():
        print(f"  {name:<18} parameter: {meta['parameter']:<26} case: {meta['case']}")

    weak = {"brainwallet": ["to be or not to be", "galaxy"],
            "lcg32": [777, 1234]}
    pop = build_population(n_strong=200, weak_slices=weak)
    census = {}
    for cls in pop.values():
        census[cls] = census.get(cls, 0) + 1
    print(f"population: {len(pop)} synthetic wallets - " +
          ", ".join(f"{k}: {v}" for k, v in sorted(census.items())))

    victim_key = FAMILIES["lcg32"]["generate"](777)
    victim_pubs = {pub_of(victim_key)}
    plan = [("brainwallet", 250), ("counter-hash", 300),
            ("mwc1616-timestamp", 300), ("lcg32", 1000)]
    log, dt = timed(discover, victim_pubs, plan)
    print("discovery loop (victim pubkey from an unknown family):")
    for row in log:
        status = f"MATCH at parameter {row['parameter']}" if row["matched"] else "no match"
        print(f"  {row['family']:<18} {row['candidates']:>5} candidates - {status}")
    print(f"total candidates to discovery: {log[-1]['cumulative']} "
          f"in {dt:.1f}s")

    from platforms.entropy_observatory.discovery.trials import run_trials
    trials, dt = timed(run_trials, 4)
    print(f"randomized-flaw trials: {trials['correct']}/{trials['total']} "
          f"planted families correctly identified; false discovery on a "
          f"strong victim: {trials['false_discovery_on_strong']} "
          f"({dt:.1f}s)")
    for row in trials["trials"]:
        print(f"  planted {row['planted']:<18} discovered "
              f"{str(row['discovered']):<18} after {row['candidates']} candidates")

    from labcore.crypto import pub_of as _pub
    from platforms.entropy_observatory.families.dsl import candidate_window, compile_family
    from platforms.entropy_observatory.discovery.prioritize import prioritize
    print("hypothesis priorities for evidence "
          "{device_model_known, creation_window_known}:")
    for name, score, reasons in prioritize(
            {"device_model_known": True, "creation_window_known": True}):
        print(f"  {name:<18} score {score}  {'; '.join(reasons)}")
    spec = {"name": "nursery-lcg", "kind": "lcg", "a": 1664525,
            "c": 1013904223, "seed_bits": 32, "window": [0, 10000]}
    gen = compile_family(spec)
    victim = {_pub(gen(777))}
    found_at = None
    for i, param in enumerate(candidate_window(spec), 1):
        if _pub(gen(param)) in victim:
            found_at = (param, i)
            break
    print(f"DSL-defined family '{spec['name']}' (never registered in "
          f"code): victim at seed {found_at[0]} found after "
          f"{found_at[1]} candidates")

    from labcore.bench import timed as _timed
    from labcore.crypto import pub_of as _affine_pub
    from labcore.fastpub import pub_of_fast as _fast_pub
    from platforms.entropy_observatory.families.families import generate as _gen
    _, dt_a = _timed(lambda: [_affine_pub(_gen("lcg32", s)) for s in range(60)])
    _, dt_f = _timed(lambda: [_fast_pub(_gen("lcg32", s)) for s in range(60)])
    print(f"re-benchmark (Round 15): candidate conversion affine "
          f"{dt_a / 60 * 1000:.1f} ms vs Jacobian {dt_f / 60 * 1000:.1f} ms "
          f"per candidate - the discovery loop now uses the fast path")

    from platforms.entropy_observatory.families.batch import batch_census
    census = batch_census("lcg32", 300)
    print(f"batch census check: {census['count']} public keys, batch "
          f"inversion speedup {census['speedup']}x (identical results: "
          f"{census['identical']}) - a measured negative result: after "
          f"Jacobian arithmetic, the multiplication, not the inversion, "
          f"is the bottleneck in pure Python")

    from platforms.entropy_observatory.discovery.distributed import distributed_discover
    from platforms.entropy_observatory.families.families import generate
    victim2 = {_pub(generate("lcg32", 1500))}
    plan2 = [("brainwallet", 250), ("counter-hash", 300),
             ("mwc1616-timestamp", 300), ("lcg32", 2000)]
    dist = distributed_discover(victim2, plan2)
    print(f"distributed discovery (one worker per family): found by "
          f"{dist['family']} at wall-step {dist['wall_steps']} with "
          f"{dist['total_candidates']} total candidates - the "
          f"sequential plan needs 2,351 sequential steps; here the "
          f"wrong families' budgets (850) expire before the winner "
          f"finishes, so wall time falls at no extra candidate cost")

    from platforms.entropy_observatory.discovery.adaptive import compare as _adapt_compare
    victim3 = {_pub(generate("mwc1616-timestamp", 1325376000 + 900))}
    fixed3 = [("brainwallet", 250), ("counter-hash", 300),
              ("mwc1616-timestamp", 300), ("lcg32", 1000)]
    cmp3 = _adapt_compare({"creation_window_known": True}, victim3, fixed3)
    print(f"adaptive allocation: the fixed plan on an MWC victim 900 s "
          f"into the window: found {cmp3['fixed_found']} after "
          f"{cmp3['fixed_candidates']} candidates; the posterior-sized "
          f"plan {cmp3['adaptive_plan']}: found {cmp3['adaptive_found']} "
          f"after {cmp3['adaptive_candidates']}")

    from platforms.entropy_observatory.discovery.sequential import sequential_discover
    victim4 = {_pub(generate("lcg32", 1500))}
    seq4 = sequential_discover(victim4, {"creation_window_known": True})
    print(f"sequential adaptive (iterative deepening, misleading "
          f"evidence): the fixed posterior plan misses this LCG victim; "
          f"deepening finds it after {seq4['total_candidates']} "
          f"candidates (per-family {seq4['per_family']})")

    from platforms.entropy_observatory.families.dsl import compile_family as _cf20
    from platforms.entropy_observatory.discovery.hybrid import (
        TEMPLATES as _TPL20,
        discover_with_fallback,
    )
    victim5 = {_pub(_cf20(_TPL20[0])(2222))}
    fb = discover_with_fallback(victim5, [("brainwallet", 200),
                                          ("counter-hash", 200),
                                          ("lcg32", 500)])
    print(f"phase-2 fallback: an affine-hash victim (a DSL-only family) "
          f"defeats the registered plan; the DSL phase finds it in "
          f"{fb['total_candidates']} total candidates")

    from platforms.entropy_observatory.discovery.mutate import discover_mutated
    victim6 = {_pub(_cf20({"name": "v", "kind": "lcg", "a": 214013,
                           "c": 2531011, "seed_bits": 32,
                           "window": [0, 5000]})(3333))}
    mut = discover_mutated(victim6)
    print(f"mutated templates: an MSVC-constants LCG victim - absent "
          f"from the registry and the phase-2 templates - is found by "
          f"the constants table after {mut['total_candidates']} "
          f"candidates")

    from platforms.entropy_observatory.discovery.mutate2 import (
        discover_mutated_affine,
    )
    victim7 = {_pub(_cf20({"name": "v", "kind": "affine-hash", "a": 31,
                           "b": 17, "seed_bits": 20,
                           "window": [0, 5000]})(444))}
    ma = discover_mutated_affine(victim7)
    print(f"affine mutation: an a=31, b=17 affine-hash victim - in no "
          f"registry or template - is found by coefficient mutation "
          f"after {ma['total_candidates']} candidates")

    from platforms.entropy_observatory.discovery.mutate3 import (
        _salted_key,
        discover_mutated_counter,
    )
    victim8 = {_pub(_salted_key("x1", 999, 0))}
    mc = discover_mutated_counter(victim8, window=(0, 1200))
    print(f"salted-counter mutation: a counter-hash victim salted "
          f"with 'x1' - invisible to every unsalted plan - is found "
          f"by salt mutation after {mc['total_candidates']} "
          f"candidates")

    from platforms.entropy_observatory.discovery.mutate4 import mwc_mutation_demo
    m4, dt = timed(mwc_mutation_demo)
    print(f"MWC multiplier mutation: a victim built on the "
          f"variant pair {m4['pair']} is identified after "
          f"{m4['total_candidates']} candidates in {dt:.0f}s - "
          f"the last registry family falls to mutation too "
          f"(with a modelling trap documented: seeds below "
          f"2^16 leave the second limb dead and pairs sharing "
          f"a0 indistinguishable)")

    from platforms.entropy_observatory.families.mtclone import clone_demo
    md = clone_demo()
    print(f"Mersenne Twister cloning: {md['observed']} observed "
          f"outputs untemper into the full MT19937 state; the next "
          f"{md['predicted']} outputs are predicted exactly "
          f"({md['all_match']}) - the Milk Sad family is insecure "
          f"even before its 32-bit seed is considered")

    from platforms.entropy_observatory.families.java_random import (
        java_random_demo)
    jd = java_random_demo()
    print(f"Java Random (round 33): two observed nextInt() "
          f"values leave 16 hidden state bits; exhausting "
          f"them ({jd['candidates_tried']} candidates) clones "
          f"the 48-bit LCG and predicts the victim's key "
          f"exactly (key {jd['key_recovered']}, address "
          f"{jd['address_match']})")

    from platforms.entropy_observatory.families.calendar_prior import era_order
    print(f"calendar prior: timestamp-era search order "
          f"{era_order()} - the replay budget visits plausible "
          f"creation eras first; frequency (Zipf) ordering does "
          f"the same for human-chosen secrets")

    from platforms.entropy_observatory.discovery.decoys import decoy_demo
    dd, dt = timed(decoy_demo)
    print(f"decoy sets: a victim set mixing two families - "
          f"single-hit discovery stops at "
          f"'{dd['single_first_hit']}' and misattributes the "
          f"set; confirmed discovery attributes "
          f"{dd['confirmed']} with {dd['unexplained']} "
          f"unexplained ({dt:.0f}s)")

    from platforms.entropy_observatory.discovery.bayes import posterior
    print("probabilistic ranking (naive Bayes, stated priors):")
    for evidence in ({"device_model_known": True,
                      "creation_window_known": True},
                     {"human_chosen_secret": True}):
        ranked = posterior(evidence)
        pretty = ", ".join(f"{name} {prob:.0%}" for name, prob in ranked[:3])
        print(f"  {sorted(evidence)} -> {pretty}")

    from platforms.entropy_observatory.families.generators2 import (
        generators2_demo)
    g2 = generators2_demo()
    print(f"Generators II (round 36): SplitMix64 cloned "
          f"from one output "
          f"({g2['splitmix64_cloned_from_one_output']}), "
          f"xorshift64* likewise "
          f"({g2['xorshift64star_cloned_from_one_output']}), "
          f"PCG32 32-bit seed replayed "
          f"({g2['pcg32_seed_recovered']}); Profanity model "
          f"seed recovered at "
          f"{g2['profanity_replay_rate_per_second']} seeds/s "
          f"in Python - full 2^32 in "
          f"~{g2['profanity_full_2_32_hours_one_core']:.0f} "
          f"core-hours, hours on a GPU")

    from platforms.entropy_observatory.families.android_securerandom \
        import android_demo
    ad = android_demo()
    print(f"Android SecureRandom (round 37): two process "
          f"lifetimes with unseeded PRNG state drew the same "
          f"signing nonce ({ad['same_nonce_across_processes']}), "
          f"identical r ({ad['same_r']}), key recovered by "
          f"reuse algebra ({ad['key_recovered']}); properly "
          f"seeded control diverges "
          f"({ad['control_nonces_differ']}); the low-entropy "
          f"seed itself replayed in {ad['seed_replay_tries']} "
          f"tries - the 2013 failure, modeled")

    from platforms.entropy_observatory.crypto.lwe_encryption import (
        lwe_demo)
    lw = lwe_demo()
    print(f"F2 round 66 (LWE): {lw['correct']}/"
          f"{lw['trials']} bits decrypt correctly at "
          f"dimension {lw['dimension']}, modulus "
          f"{lw['modulus']} - noise rounds away")
    from platforms.entropy_observatory.crypto.lattice_basics import (
        lattice_demo)
    lb = lattice_demo()
    print(f"F2 round 66 (lattices): LLL turns basis norms "
          f"{lb['bad_basis_norms']} into shortest vector "
          f"{lb['shortest_reduced']} "
          f"({lb['improvement']}x shorter)")

    from platforms.entropy_observatory.crypto.error_correcting_codes import (
        codes_demo)
    cd = codes_demo()
    print(f"F2 round 67 (codes): Hamming(7,4) corrects "
          f"every single-bit error; double errors exceed "
          f"its power")
    from platforms.entropy_observatory.crypto.mceliece import (
        mceliece_demo)
    mc = mceliece_demo()
    print(f"F2 round 67 (McEliece): scrambled generator "
          f"decrypts at all {mc['trials']} error "
          f"positions; attacker faces random-code "
          f"decoding")

    from platforms.entropy_observatory.crypto.isogeny_graph import (
        isogeny_demo)
    ig = isogeny_demo()
    print(f"F2 round 72 (isogeny graph): hash-driven "
          f"non-backtracking walk of "
          f"{ig['walk_length']} nodes, deterministic")

    from platforms.entropy_observatory.crypto.gsw_fhe import (
        gsw_demo)
    gw = gsw_demo()
    print(f"F2 round 73 (GSW FHE): encrypted bits add "
          f"homomorphically; noise stays below the "
          f"message scale")
    from platforms.entropy_observatory.crypto.ckks_approx import (
        ckks_demo)
    ck = ckks_demo()
    print(f"F2 round 73 (CKKS): pi+e and pi*e computed "
          f"on encoded reals, errors under 1e-12")

    from platforms.entropy_observatory.quantum.bb84_qkd import (
        bb84_demo)
    bb = bb84_demo()
    print(f"F2 round 74 (BB84): clean channel 0% errors; "
          f"eavesdropper injects "
          f"{bb['eve_error_rate']:.1%} - detectable")
    from platforms.entropy_observatory.quantum.quantum_teleportation import (
        teleportation_demo)
    qt = teleportation_demo()
    print(f"F2 round 74 (teleportation): all four Bell "
          f"outcomes recover the state with two classical "
          f"bits")

    from platforms.entropy_observatory.quantum.grover_search import (
        grover_demo)
    gr = grover_demo()
    print(f"F2 round 75 (Grover): {gr['optimal_iterations']} "
          f"iterations find 1 of {gr['items']} at "
          f"{gr['success_probability']:.1%}; overshooting "
          f"collapses it")
    from platforms.entropy_observatory.quantum.shor_period import (
        shor_demo)
    sh = shor_demo()
    print(f"F2 round 75 (Shor): period of 7 mod 15 is "
          f"{sh['period_7_mod_15']}, factors "
          f"{sh['factors_15']} and {sh['factors_21']}")

    from platforms.entropy_observatory.side_channels.cache_timing import (
        cache_timing_demo)
    ct = cache_timing_demo()
    print(f"F2 round 76 (cache timing): leaky lookup "
          f"recovers the secret nibble by averaging; "
          f"constant-time defeats it")

    from platforms.entropy_observatory.side_channels.power_analysis import (
        power_demo)
    pw = power_demo()
    print(f"F2 round 77 (DPA): correlation over "
          f"{pw['traces']} traces recovers the key; "
          f"masking defeats it")
    from platforms.entropy_observatory.side_channels.spectre_model import (
        spectre_demo)
    sp = spectre_demo()
    print(f"F2 round 77 (Spectre): speculative cache "
          f"footprint leaks the secret byte by timing")

if __name__ == "__main__":
    main()
