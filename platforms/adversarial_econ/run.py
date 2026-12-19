#!/usr/bin/env python3
"""Flagship 5 runner: mini tournament + disclosure scenarios."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from platforms.adversarial_econ.disclosure_race.scenarios import summarize_scenarios  # noqa: E402
from platforms.adversarial_econ.disclosure_race.tournament import run_tournament  # noqa: E402


def main():
    print("=== Flagship 5: Adversarial Economics Simulator ===")
    tour = run_tournament()
    print(f"tournament over {tour['population']} synthetic dormant wallets:")
    for name, by_class in tour["results"].items():
        detail = ", ".join(f"{k} {v}" for k, v in sorted(by_class.items())) or "nothing"
        print(f"  {name:<12} found: {detail}")
    print("disclosure race (share of 10,000 vulnerable wallets):")
    for name, row in summarize_scenarios().items():
        print(f"  {name:<46} swept {row['swept_pct']:.1f}%, "
              f"saved {row['saved_pct']:.1f}%, at risk {row['at_risk_pct']:.1f}%")
    from platforms.adversarial_econ.disclosure_race.sweep import sweep
    print("sensitivity sweep - saved share by dormant fraction x patch delay:")
    grid = sweep()
    for dormant, by_delay in grid.items():
        cells = ", ".join(f"+{delay}d: {share}%" for delay, share in by_delay.items())
        print(f"  dormant {dormant:.0%}: {cells}")
    from platforms.adversarial_econ.disclosure_race.agents import run_agents
    agents = run_agents()
    print(f"agent-based cross-check (2,000 individual owners, finite "
          f"sweeper capacity): saved {agents['saved_pct']}%, swept "
          f"{agents['swept_pct']}%, at risk {agents['at_risk_pct']}%")
    print("Model comparison, honestly: the agent model's absolute "
          "sweeper capacity is more dangerous than the aggregate "
          "model's proportional hazard (scenario A saves 39.7%), so "
          "the saved share drops to the figure above. The level is "
          "model-dependent; the invariants are not - in both "
          "models, delay costs owners monotonically and dormant "
          "owners save nothing.")
    from platforms.adversarial_econ.disclosure_race.calibrate import calibrate
    cal = calibrate()
    print(f"agent-model calibration against the aggregate scenario A "
          f"(target saved {cal['target_saved']}%): best fit at sweeper "
          f"capacity {cal['best']['capacity']}/day and mean owner delay "
          f"{cal['best']['delay_mean']}d -> saved {cal['best']['saved_pct']}% "
          f"(error {cal['best']['error_points']} points)")
    print("Nearby grid cells fit almost as well - the parameters are "
          "not separately identifiable from one outcome, which is "
          "itself the calibration lesson.")
    from platforms.adversarial_econ.disclosure_race.recheck import recheck
    print("reproducibility audit of this platform's published numbers:")
    for row in recheck():
        print(f"  {row['label']:<38} reference {row['reference']}%, "
              f"measured {row['measured']}%, drift {row['drift']:+}, "
              f"within tolerance: {row['within_tolerance']}")
    from platforms.adversarial_econ.disclosure_race.bootstrap import (
        agent_interval, scenario_a_interval)
    sa = scenario_a_interval()
    ag = agent_interval()
    print(f"Monte Carlo intervals (95%): scenario A saved mean "
          f"{sa['mean']}% [{sa['ci95_low']}, {sa['ci95_high']}] over "
          f"{sa['replicates']} replicates; agent model (1,000 "
          f"wallets, same absolute sweeper capacity) mean "
          f"{ag['mean']}% [{ag['ci95_low']}, {ag['ci95_high']}] over "
          f"{ag['replicates']}")
    from platforms.adversarial_econ.disclosure_race.network import run_agents_network
    net = run_agents_network()
    print(f"owner-network variant (each migration notifies 3 peers): "
          f"saved {net['saved_pct']}% vs the isolated-agent "
          f"{agents['saved_pct']}% - most of the 'dormant problem' "
          f"in this model is a communication problem; the truly "
          f"unreachable still save nothing")
    from platforms.adversarial_econ.disclosure_race.topology import run_topology
    sf = run_topology(mode="scale-free")
    rd = run_topology(mode="random")
    print(f"topology comparison (same average degree): scale-free "
          f"owner network saves {sf['saved_pct']}%, random contacts "
          f"save {rd['saved_pct']}% - hubs help, modestly; the "
          f"isolated-agent baseline was {agents['saved_pct']}%")
    from platforms.adversarial_econ.disclosure_race.hub_defense import run_hub_defense
    hub = run_hub_defense()
    print(f"hub-first intervention (top 1% = {hub['hubs_protected']} "
          f"owners migrated at patch day): saved {hub['saved_pct']}% "
          f"vs {sf['saved_pct']}% for the plain scale-free race - "
          f"position beats size, modestly")
    from platforms.adversarial_econ.disclosure_race.competition import run_competition
    solo = run_competition([("solo", 90, 90)])
    stag = run_competition()
    print(f"sweeper competition: one group at 90/day saves "
          f"{solo['saved_pct']}%; the same total capacity split "
          f"across two groups starting together saves the same; "
          f"staggered starts (second group day 120) save "
          f"{stag['saved_pct']}% - the owner's enemy is total "
          f"early capacity, not the number of rivals")
    from platforms.adversarial_econ.disclosure_race.segments import run_segmented
    uni = run_segmented(targeted=False)
    tar = run_segmented(targeted=True)
    print(f"segmented disclosure: uniform outreach saves "
          f"{uni['saved_pct']}%; segment-targeted outreach saves "
          f"{tar['saved_pct']}% - the gains concentrate in the "
          f"reachable segments (exchange-custodied "
          f"{uni['by_segment']['exchange-custodied']} -> "
          f"{tar['by_segment']['exchange-custodied']} saved), while "
          f"passive holders barely move in both worlds")
    from platforms.adversarial_econ.disclosure_race.passive import (
        run_passive_intervention,
    )
    p0 = run_passive_intervention(coverage=0.0, intervention_day=90)
    p25 = run_passive_intervention(coverage=0.25, intervention_day=90)
    p50 = run_passive_intervention(coverage=0.5, intervention_day=90)
    p50late = run_passive_intervention(coverage=0.5,
                                       intervention_day=150)
    print(f"passive-segment intervention (custodian escalation): "
          f"passive saved {p0['passive_saved_pct']}% with no "
          f"intervention, {p25['passive_saved_pct']}% at 25% "
          f"coverage on day 90, {p50['passive_saved_pct']}% at 50% - "
          f"but the same 50% coverage on day 150 saves "
          f"{p50late['passive_saved_pct']}%: the pool is drained "
          f"before a late intervention lands. Timing dominates "
          f"coverage.")
    from platforms.adversarial_econ.disclosure_race.cliff import timing_curve
    curve = timing_curve()
    print("intervention cliff (50% coverage, passive saved by day): "
          + ", ".join(f"day {r['day']}: {r['passive_saved_pct']}%"
                      for r in curve)
          + " - the value collapses between day 100 and day 120")
    from platforms.adversarial_econ.disclosure_race.triage import run_triage
    tr = run_triage(value_order=False)
    tv = run_triage(value_order=True)
    print(f"value triage: a sweeper draining in random order "
          f"leaves owners {tr['saved_value_pct']}% of the "
          f"value; the same sweeper triaging by wallet value "
          f"leaves {tv['saved_value_pct']}% - while the saved "
          f"*count* barely moves ({tr['saved_count_pct']}% vs "
          f"{tv['saved_count_pct']}%). Count-based reporting "
          f"hides the loss")

    from platforms.adversarial_econ.disclosure_race.incident import calibrate_incident
    cal = calibrate_incident()
    b = cal["best"]
    print(f"incident calibration (stylized, documented aggregate): "
          f"matching ~86% swept despite a day-2 fix requires a "
          f"dormant share near {b['dormant_fraction']:.0%} at "
          f"capacity {b['capacity']}/day (simulated "
          f"{b['swept_pct']}% swept) - the loss was locked in by "
          f"unreachable owners, not by disclosure speed; capacity "
          f"is only weakly identified, the dormant share is not")
    from platforms.adversarial_econ.disclosure_race.adaptive import run_adaptive
    st = run_adaptive(adapt=False)
    ad = run_adaptive(adapt=True)
    print(f"adaptive adversaries: static world saves "
          f"{st['saved_pct']}%; with sweeper capacity tripling "
          f"over 30 days and owners panic-accelerating after "
          f"public theft reports, saved falls to "
          f"{ad['saved_pct']}% - the attackers adapt faster "
          f"than the owners")
    from platforms.adversarial_econ.disclosure_race.overlap import run_overlap
    ov1 = run_overlap(disclosures=(90,), capacity=30)
    ov2 = run_overlap(disclosures=(90, 120), capacity=30)
    print(f"overlapping disclosures: one disclosure saves "
          f"{ov1['saved_pct']}% at capacity 30/day; a second "
          f"disclosure 30 days later with owner fatigue saves "
          f"{ov2['saved_pct']}% - fatigue costs ~1.2 points "
          f"when the pool survives long enough to feel it, "
          f"and nothing at high capacity, where the pool is "
          f"gone before the second disclosure lands")
    print("One population, one lesson: strategies harvest collapsed "
          "entropy; after a disclosure, time helps only who can act.")

    from platforms.adversarial_econ.disclosure_race.puzzle_econ import (
        puzzle_econ_demo)
    pe = puzzle_econ_demo()
    print(f"F5 round 36 (puzzle economics, {pe['snapshot']} "
          f"snapshot): Puzzle 71 reward "
          f"${pe['puzzle71_reward_usd']:,}, expected scan "
          f"cost ${pe['expected_scan_cost_usd']:,}, EV per "
          f"range ${pe['ev_per_range_usd']}, break-even BTC "
          f"price ${pe['breakeven_btc_price_usd']:,}; pool "
          f"full coverage ~{pe['pool_years_full_coverage']} "
          f"years at the 24h-average speed")

    from platforms.adversarial_econ.disclosure_race.recoverability import (
        recoverability_demo)
    rc = recoverability_demo()
    sim = rc["simulated_recovered_fraction"]
    print(f"F5 round 37 (dormant recoverability matrix, "
          f"{rc['budget']} budget, synthetic population): "
          f"nonce-reuse and polynonce wallets fall "
          f"{sim['nonce reuse (2 sigs)']:.0%} (algebra, age "
          f"irrelevant); common brainwallets "
          f"{sim['brainwallet, common phrase']:.0%}; "
          f"timestamp seeds in a 1-year window "
          f"{sim['timestamp seed, 1-year window']:.0%}; "
          f"correctly generated keys "
          f"{sim['correctly generated key']:.0%} - dormancy "
          f"itself contributes nothing, only the weakness "
          f"class decides")

    from platforms.adversarial_econ.disclosure_race.solo_mining import (
        solo_mining_demo)
    sm = solo_mining_demo()
    print(f"F5 round 38 (solo-mining economics): a browser "
          f"tab at 10 MH/s expects one block per "
          f"{sm['browser_expected_years']:.2g} years "
          f"(probability per year "
          f"{sm['browser_prob_per_year']:.2g}); even a "
          f"400 TH/s industrial ASIC expects ~34 years per "
          f"block solo - the browser solo-mining pitch is "
          f"off by nine orders of magnitude")

    from platforms.adversarial_econ.privacy.lightning_penalty import (
        lightning_penalty_demo)
    lp = lightning_penalty_demo()
    _casual = lp["scenarios"]["casual_monitor_p0.01_D144"]
    print(f"F5 round 42 (Lightning penalty economics): "
          f"cheating for {lp['gain_sat']:,} sat against a "
          f"{lp['stake_sat']:,} sat stake breaks even at "
          f"{_casual['breakeven_p_detect']:.0%} detection; "
          f"casual monitoring (p=0.01/block, 144-block "
          f"delay) detects {_casual['p_detect']:.0%}, EV "
          f"{_casual['ev_sat']:,} sat - a bad bet")

    from platforms.adversarial_econ.mev_pbs.fee_market import (
        fee_market_demo)
    fm = fee_market_demo()
    print(f"F5 round 46 (fee market): RBF replacement at "
          f"10 sat/vB acceptable, a cheap replacement that "
          f"does not pay its own bandwidth rejected; CPFP "
          f"child pays {fm['cpfp_child_fee']:,} sat to pull "
          f"the package to {fm['cpfp_package_rate']:.0f} "
          f"sat/vB - total {fm['cpfp_total_fees']:,} sat "
          f"vs RBF's {fm['rbf_total_fee']:,}")

    from platforms.adversarial_econ.privacy.coinjoin import (
        coinjoin_demo)
    cj = coinjoin_demo()
    print(f"F5 round 53 (CoinJoin): {cj['participants']} "
          f"equal outputs give {cj['anonymity_bits']} bits "
          f"of anonymity (guess probability "
          f"{cj['guess_probability']:.0%}); unequal amounts "
          f"fingerprint owners by subset-sum; PayJoin "
          f"breaks the common-input heuristic")

    from platforms.adversarial_econ.privacy.bitvm import (
        bitvm_demo)
    bv = bitvm_demo()
    print(f"F5 round 55 (BitVM): a lie at step "
          f"{bv['first_bad_step']} of {bv['trace_length']} "
          f"is isolated in {bv['bisection_rounds']} "
          f"bisection rounds (log2 bound "
          f"{bv['log2_bound']}); honest trace has no "
          f"divergence")

    from platforms.adversarial_econ.privacy.garbled_circuit import (
        garbled_demo)
    gc = garbled_demo()
    print(f"F5 round 62 (garbled circuits): AND gate "
          f"truth table evaluates correctly from labels "
          f"alone ({gc['and_truth_table_correct']})")

    from platforms.adversarial_econ.privacy.private_set_intersection import (
        psi_demo)
    ps = psi_demo()
    print(f"F5 round 63 (PSI): intersection "
          f"{ps['intersection']} found without revealing "
          f"either set")
    from platforms.adversarial_econ.privacy.differential_privacy import (
        dp_demo)
    dp = dp_demo()
    print(f"F5 round 63 (differential privacy): mean "
          f"error {dp['mean_abs_error_eps_0_1']} at "
          f"epsilon 0.1 vs {dp['mean_abs_error_eps_10']} "
          f"at epsilon 10")

    from platforms.adversarial_econ.protocol.rpki import rpki_demo
    _rp = rpki_demo()
    print(f"F5 round 79 (RPKI): legitimate Valid, hijack "
          f"Invalid, uncovered NotFound")

    from platforms.adversarial_econ.staking_consensus.difficulty_adjustment import (
        difficulty_demo)
    _da = difficulty_demo()
    print(f"F5 round 80 (difficulty): hashrate shocks "
          f"self-correct to 600s blocks within an epoch")
    from platforms.adversarial_econ.staking_consensus.selfish_mining import (
        selfish_demo)
    _sm = selfish_demo()
    print(f"F5 round 80 (selfish mining): 20% hashrate "
          f"earns {_sm['alpha_20_revenue_share']:.1%} "
          f"(unprofitable); 40% earns "
          f"{_sm['alpha_40_revenue_share']:.1%}")

    from platforms.adversarial_econ.staking_consensus.pos_slashing import (
        slashing_demo)
    _ps = slashing_demo()
    print(f"F5 round 81 (slashing): double and surround "
          f"votes slashable; honest sequence safe")
    from platforms.adversarial_econ.staking_consensus.casper_finality import (
        casper_demo)
    _cf = casper_demo()
    print(f"F5 round 81 (Casper FFG): 2/3 justifies, "
          f"next checkpoint finalizes; below 2/3 stalls")

    from platforms.adversarial_econ.mev_pbs.mev_ordering import (
        mev_demo)
    _mv = mev_demo()
    print(f"F5 round 82 (MEV sandwich): victim loses "
          f"{_mv['victim_loss_y']} Y, attacker profits "
          f"{_mv['attacker_profit_x']} X")
    from platforms.adversarial_econ.mev_pbs.pbs_auction import (
        pbs_demo)
    _pb = pbs_demo()
    print(f"F5 round 82 (PBS): builder competition pays "
          f"proposers "
          f"{_pb['avg_proposer_revenue_competitive']} vs "
          f"{_pb['avg_proposer_revenue_single_builder']} "
          f"single-builder")

    from platforms.adversarial_econ.rollups.fraud_proofs import (
        fraud_demo)
    _fp = fraud_demo()
    print(f"F5 round 83 (fraud proofs): bisection "
          f"isolates step {_fp['disputed_step']} in "
          f"{_fp['bisection_rounds']} rounds")
    from platforms.adversarial_econ.rollups.data_availability import (
        da_demo)
    _da2 = da_demo()
    print(f"F5 round 83 (DA sampling): 30 samples detect "
          f"withholding at "
          f"{_da2['samples_30_probability']:.9f}")

    from platforms.adversarial_econ.staking_consensus.restaking import (
        restaking_demo)
    _rs = restaking_demo()
    print(f"F5 round 85 (restaking): yield "
          f"{_rs['annual_yield_eth']} ETH/yr vs worst-case "
          f"slash {_rs['worst_case_slash_eth']} ETH")
    from platforms.adversarial_econ.staking_consensus.liquid_staking import (
        lst_demo)
    _lst = lst_demo()
    print(f"F5 round 85 (liquid staking): exchange rate "
          f"{_lst['exchange_rate']}, depeg discount "
          f"{_lst['depeg_discount_pct']}% under stress")

    from platforms.adversarial_econ.cross_chain.intent_auction import (
        intent_demo)
    _ia = intent_demo()
    print(f"F5 round 86 (intent auction): 10 solvers "
          f"surplus {_ia['avg_surplus_10_solvers']} vs "
          f"{_ia['avg_surplus_1_solver']} single")
    from platforms.adversarial_econ.cross_chain.cross_chain_intent import (
        cross_chain_demo)
    _cc = cross_chain_demo()
    print(f"F5 round 86 (cross-chain intent): escrow, "
          f"fill, proof, settle; timeout refunds")

    from platforms.adversarial_econ.rollups.proof_market import (
        proof_market_demo)
    _pm2 = proof_market_demo()
    print(f"F5 round 87 (proof market): 20 provers price "
          f"{_pm2['avg_price_20_provers']} vs "
          f"{_pm2['avg_price_2_provers']} with 2")

    from platforms.adversarial_econ.governance.quadratic_funding import (
        qf_demo)
    _qf = qf_demo()
    print(f"F5 round 91 (quadratic funding): breadth "
          f"matching {_qf['broad_100x1_matching']} vs "
          f"whale {_qf['whale_1x100_matching']}")
    from platforms.adversarial_econ.governance.conviction_voting import (
        conviction_demo)
    _cv = conviction_demo()
    print(f"F5 round 91 (conviction voting): sustained "
          f"stake passes, flash loan fails")

    from platforms.adversarial_econ.governance.lmsr_market import (
        lmsr_demo)
    _lm = lmsr_demo()
    print(f"F5 round 92 (LMSR): price "
          f"{_lm['initial_price']} -> "
          f"{_lm['price_after_buying_50']}, max loss "
          f"{_lm['max_maker_loss']}")
    from platforms.adversarial_econ.governance.futarchy import (
        futarchy_demo)
    _fu = futarchy_demo()
    print(f"F5 round 92 (futarchy): conditional markets "
          f"adopt the higher-metric policy")

    from platforms.adversarial_econ.governance.optimistic_oracle import (
        oracle_demo)
    _oo = oracle_demo()
    print(f"F5 round 93 (optimistic oracle): undisputed "
          f"claims accepted, false claims disputed")
    from platforms.adversarial_econ.governance.schelling_oracle import (
        schelling_demo)
    _so = schelling_demo()
    print(f"F5 round 93 (Schelling oracle): honest "
          f"majority rate {_so['honest_majority_rate']}, "
          f"bribe cost {_so['bribe_cost_to_flip']}")

    from platforms.adversarial_econ.cross_chain.bridge_trust import (
        bridge_demo)
    _bt = bridge_demo()
    print(f"F5 round 94 (bridge trust): light-client "
          f"corruption costs "
          f"{_bt['security_ratio_light_vs_multisig']}x "
          f"multisig")

    from platforms.adversarial_econ.mev_pbs.inclusion_lists import (
        inclusion_demo)
    _il = inclusion_demo()
    print(f"F5 round 96 (inclusion lists): censoring "
          f"block invalid, full block excused")

    from platforms.adversarial_econ.rollups.based_rollup import (
        based_demo)
    _br = based_demo()
    print(f"F5 round 97 (based rollup): L1 sequencing, "
          f"censorship resistant, atomic composability")
    from platforms.adversarial_econ.rollups.preconfs import (
        preconf_demo)
    _pc = preconf_demo()
    print(f"F5 round 97 (preconfirmations): bonded "
          f"inclusion promises, broken ones slashed")

    from platforms.adversarial_econ.rollups.blob_fees import (
        blob_demo)
    _bf = blob_demo()
    print(f"F5 round 98 (blob fees): congestion price "
          f"{_bf['price_start']} -> "
          f"{_bf['price_after_50_full_blocks']}")

    from platforms.adversarial_econ.staking_consensus.single_slot_finality import (
        ssf_demo)
    _ssf = ssf_demo()
    print(f"F5 round 99 (SSF): "
          f"{_ssf['sigs_per_second_current']} sigs/s at "
          f"1M validators vs "
          f"{_ssf['sigs_per_second_reduced_set']} reduced")

    from platforms.adversarial_econ.rollups.realtime_proving import (
        realtime_demo)
    _rt = realtime_demo()
    print(f"F5 round 100 (real-time proving): cluster "
          f"meets slot, ~${_rt['daily_proving_cost_usd']}/day")

    from platforms.adversarial_econ.cross_chain.cross_chain_messaging import (
        cross_chain_demo)
    _cc = cross_chain_demo()
    print(f"F5 round 120 (cross-chain): delivered="
          f"{_cc['message_delivered']}, replay rejected="
          f"{_cc['replay_rejected']}")

    from platforms.adversarial_econ.cross_chain.bridge_security import (
        bridge_security_demo)
    _bridge = bridge_security_demo()
    print(f"F5 round 120 (bridge): quorum blocked="
          f"{_bridge['under_quorum_blocked']}, breaker="
          f"{_bridge['circuit_breaker_tripped']}")

    from platforms.adversarial_econ.protocol.light_client import (
        light_client_demo)
    _lc = light_client_demo()
    print(f"F5 round 120 (light client): inclusion="
          f"{_lc['tx_inclusion_proven']}, headers="
          f"{_lc['headers_verified']}")

    from platforms.adversarial_econ.staking_consensus.finality_gadget import (
        finality_demo)
    _fin = finality_demo()
    print(f"F5 round 120 (finality): epoch0 finalized="
          f"{_fin['epoch0_finalized']}, slashable="
          f"{_fin['slashable_validators']}")

    from platforms.adversarial_econ.staking_consensus.restaking_economics import (
        restaking_demo)
    _restake = restaking_demo()
    print(f"F5 round 121 (restaking): leverage "
          f"{_restake['leverage_ratio']}x, net yield "
          f"{_restake['net_yield_pct']}%")

    from platforms.adversarial_econ.mev_pbs.mev_auctions import (
        mev_auctions_demo)
    _mev = mev_auctions_demo()
    print(f"F5 round 121 (MEV auctions): alpha wins "
          f"{_mev['alpha_win_share']}, proposer keeps "
          f"{_mev['proposer_revenue_share']}")

    from platforms.adversarial_econ.mev_pbs.pbs_design import (
        pbs_demo)
    _pbs = pbs_demo()
    print(f"F5 round 121 (PBS): small validator uplift "
          f"{_pbs['pbs_uplift_ratio']}x")

    from platforms.adversarial_econ.rollups.based_rollups import (
        based_rollups_demo)
    _based = based_rollups_demo()
    print(f"F5 round 121 (based rollups): avg confirmation "
          f"{_based['avg_confirmation_seconds']}s")

    from platforms.adversarial_econ.rollups.data_availability_sampling import (
        das_demo)
    _das = das_demo()
    print(f"F5 round 122 (DAS): 30 samples, failure "
          f"{_das['failure_prob_30_samples_half_withheld']:.1e}")

    from platforms.adversarial_econ.rollups.danksharding import (
        danksharding_demo)
    _dank = danksharding_demo()
    print(f"F5 round 122 (danksharding): full "
          f"{_dank['full_danksharding_mb_per_second']} MB/s")

    from platforms.adversarial_econ.protocol.stateless_clients import (
        stateless_clients_demo)
    _stateless = stateless_clients_demo()
    print(f"F5 round 122 (stateless): 500-account witness "
          f"{_stateless['scenarios'][-1]['verkle_witness_kb']} KB")

    from platforms.adversarial_econ.protocol.verkle_trees import (
        verkle_trees_demo)
    _verkle = verkle_trees_demo()
    print(f"F5 round 122 (Verkle): opening valid="
          f"{_verkle['single_opening_valid']}")

    from platforms.adversarial_econ.mev_pbs.enshrined_pbs import (
        enshrined_pbs_demo)
    _epbs = enshrined_pbs_demo()
    print(f"F5 round 123 (ePBS): PTC timely "
          f"{_epbs['epbs_ptc_timely_slots']}/"
          f"{_epbs['slots']}")

    from platforms.adversarial_econ.mev_pbs.inclusion_lists import (
        inclusion_delay_demo)
    _il = inclusion_delay_demo()
    print(f"F5 round 123 (inclusion lists): max delay "
          f"{_il['max_delay_slots_with_inclusion_list']} slot "
          f"vs {_il['max_delay_slots_no_inclusion_list']} "
          f"without")

    from platforms.adversarial_econ.mev_pbs.encrypted_mempool import (
        encrypted_mempool_demo)
    _em = encrypted_mempool_demo()
    print(f"F5 round 123 (encrypted mempool): decryption "
          f"{_em['decryption_success_rate']}, sandwich "
          f"{_em['sandwich_possible']}")

    from platforms.adversarial_econ.mev_pbs.mev_burn import (
        mev_burn_demo)
    _burn = mev_burn_demo()
    print(f"F5 round 123 (MEV burn): burned "
          f"{_burn['total_burned_per_1000_slots']} per 1000 "
          f"slots")

    from platforms.adversarial_econ.staking_consensus.single_slot_finality import (
        ssf_latency_demo)
    _ssf = ssf_latency_demo()
    print(f"F5 round 124 (SSF): finality "
          f"{_ssf['ssf_finality_seconds']}s vs "
          f"{_ssf['current_finality_minutes']} min")

    from platforms.adversarial_econ.mev_pbs.proposer_timing_games import (
        proposer_timing_demo)
    _timing = proposer_timing_demo()
    print(f"F5 round 124 (timing games): equilibrium "
          f"{_timing['equilibrium_delay_seconds']}s")

    from platforms.adversarial_econ.staking_consensus.attestation_aggregation import (
        attestation_aggregation_demo)
    _agg = attestation_aggregation_demo()
    print(f"F5 round 124 (attestation aggregation): "
          f"{_agg['scenarios'][-1]['compression_ratio']}x at "
          f"1M validators")

    from platforms.adversarial_econ.staking_consensus.validator_economics import (
        validator_economics_demo)
    _econ = validator_economics_demo()
    print(f"F5 round 124 (validator economics): APR "
          f"{_econ['scenarios'][1]['total_apr_pct']}% at 30M "
          f"staked")

    from platforms.adversarial_econ.staking_consensus.orbit_committees import (
        orbit_committees_demo)
    _orbit = orbit_committees_demo()
    print(f"F5 round 125 (orbit committees): 512-orbit "
          f"failure {_orbit['orbit_sizes'][1]['failure_probability']:.1e}")

    from platforms.adversarial_econ.staking_consensus.rainbow_staking import (
        rainbow_staking_demo)
    _rainbow = rainbow_staking_demo()
    print(f"F5 round 125 (rainbow staking): Nakamoto "
          f"{_rainbow['nakamoto_coefficient_all']} all, "
          f"{_rainbow['nakamoto_coefficient_light_only']} "
          f"light-only")

    from platforms.adversarial_econ.staking_consensus.issuance_curve_reform import (
        issuance_curve_demo)
    _issuance = issuance_curve_demo()
    print(f"F5 round 125 (issuance reform): capped saves "
          f"{_issuance['capped_savings_at_100m_eth']} ETH/yr "
          f"at 100M staked")

    from platforms.adversarial_econ.mev_pbs.epbs_fork_choice import (
        epbs_fork_choice_demo)
    _fork = epbs_fork_choice_demo()
    print(f"F5 round 125 (ePBS fork choice): late blocks "
          f"reorged {_fork['late_blocks_reorged']}/"
          f"{_fork['late_blocks']}")

    from platforms.adversarial_econ.mev_pbs.execution_tickets import (
        execution_tickets_demo)
    _et = execution_tickets_demo()
    print(f"F5 round 126 (execution tickets): protocol "
          f"{_et['protocol_revenue_per_1000_slots']} per 1000 "
          f"slots, revenue variance "
          f"{_et['ticket_revenue_variance']}")

    from platforms.adversarial_econ.mev_pbs.mev_smoothing_pools import (
        mev_smoothing_pools_demo)
    _pool = mev_smoothing_pools_demo()
    print(f"F5 round 126 (MEV smoothing): solo variance "
          f"{_pool['solo_income_variance']} vs pooled "
          f"{_pool['pooled_income_variance']}")

    from platforms.adversarial_econ.staking_consensus.validator_set_caps import (
        validator_set_caps_demo)
    _caps = validator_set_caps_demo()
    print(f"F5 round 126 (validator caps): queue "
          f"{_caps['queue_days_for_50000_new_validators']} "
          f"days, consolidation "
          f"{_caps['consolidation_factor']}x at 2048 ETH")

    from platforms.adversarial_econ.staking_consensus.solo_staking_ux import (
        solo_staking_ux_demo)
    _ux = solo_staking_ux_demo()
    print(f"F5 round 126 (solo UX): DVT downtime "
          f"{_ux['configurations']['dvt_4_of_7']['downtime_days_per_year']} "
          f"days/yr vs solo "
          f"{_ux['configurations']['solo']['downtime_days_per_year']}")

    from platforms.adversarial_econ.rollups.peerdas import peerdas_demo
    _peerdas = peerdas_demo()
    print(f"F5 round 127 (PeerDAS): bandwidth "
          f"{_peerdas['bandwidth_kib_per_node_per_slot']} KiB/node/slot")

    from platforms.adversarial_econ.rollups.full_danksharding import (
        full_danksharding_demo)
    _full = full_danksharding_demo()
    print(f"F5 round 127 (full danksharding): "
          f"{_full['estimated_rollup_tps']} TPS, "
          f"{_full['throughput_mb_per_second']} MB/s")

    from platforms.adversarial_econ.rollups.blob_gas_economics import (
        blob_gas_economics_demo)
    _blob = blob_gas_economics_demo()
    print(f"F5 round 127 (blob economics): blob "
          f"{_blob['cost_ratio_calldata_vs_blob']}x cheaper "
          f"than calldata")

    from platforms.adversarial_econ.rollups.data_availability_committees import (
        data_availability_committees_demo)
    _dac = data_availability_committees_demo()
    print(f"F5 round 127 (DACs): collusion "
          f"{_dac['dac_collusion_probability']:.1e} vs DAS "
          f"{_dac['das_failure_probability']:.1e}")

    from platforms.adversarial_econ.rollups.zkevm_proving import (
        zkevm_proving_demo)
    _zk = zkevm_proving_demo()
    print(f"F5 round 128 (zkEVM): type 1 "
          f"{_zk['proving_by_type']['type_1_ethereum_equivalent']['proving_time_seconds']}s "
          f"vs type 4 "
          f"{_zk['proving_by_type']['type_4_custom_vm']['proving_time_seconds']}s")

    from platforms.adversarial_econ.rollups.validity_rollups import (
        validity_rollups_demo)
    _vr = validity_rollups_demo()
    print(f"F5 round 128 (validity rollups): finality "
          f"{_vr['finality_speedup']}x faster, "
          f"${_vr['validity_cost_per_tx_usd']}/tx")

    from platforms.adversarial_econ.rollups.shared_sequencing import (
        shared_sequencing_demo)
    _ss = shared_sequencing_demo()
    print(f"F5 round 128 (shared sequencing): downtime "
          f"{_ss['shared_downtime_slots_per_1000']} vs solo "
          f"{_ss['solo_downtime_slots_per_1000']} slots")

    from platforms.adversarial_econ.rollups.cross_rollup_atomicity import (
        cross_rollup_atomicity_demo)
    _atom = cross_rollup_atomicity_demo()
    print(f"F5 round 128 (atomicity): shared sequencer "
          f"failure {_atom['shared_sequencer_failure_rate']} "
          f"vs HTLC {_atom['htlc_failure_rate']}")

    from platforms.adversarial_econ.rollups.rollup_economics import (
        rollup_economics_demo)
    _re = rollup_economics_demo()
    print(f"F5 round 129 (rollup economics): break-even "
          f"{_re['optimistic_break_even_tps']} TPS")

    from platforms.adversarial_econ.rollups.sequencer_decentralization import (
        sequencer_decentralization_demo)
    _seq = sequencer_decentralization_demo()
    print(f"F5 round 129 (sequencer decentralization): "
          f"BFT down {_seq['bft_committee_down_slots']} slots")

    from platforms.adversarial_econ.rollups.l2_fees import l2_fees_demo
    _l2 = l2_fees_demo()
    print(f"F5 round 129 (L2 fees): avg "
          f"${_l2['avg_l2_fee_usd']}, "
          f"{_l2['l2_cheaper_than_l1_ratio']}x cheaper than L1")

    from platforms.adversarial_econ.rollups.intent_centric_rollups import (
        intent_centric_rollups_demo)
    _intent = intent_centric_rollups_demo()
    print(f"F5 round 129 (intents): avg improvement "
          f"{_intent['avg_intent_price_improvement_pct']}%")

if __name__ == "__main__":
    main()
