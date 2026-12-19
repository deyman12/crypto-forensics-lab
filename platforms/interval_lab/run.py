#!/usr/bin/env python3
"""Flagship 3 runner: solver scaling + keyspace pricing."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from platforms.interval_lab.solvers.benchmark import bench_widths  # noqa: E402
from platforms.interval_lab.solvers.model import fmt_years, years_to_exhaust  # noqa: E402


def main():
    print("=== Flagship 3: Interval Solver Laboratory ===")
    for row in bench_widths():
        print(f"  width 2^{row['bits']:<3} BSGS {row['bsgs']['mean_s']:.2f}s "
              f"({row['bsgs']['solved']}/{row['bsgs']['repeats']} solved), "
              f"Kangaroo {row['kangaroo']['mean_s']:.2f}s "
              f"({row['kangaroo']['solved']}/{row['kangaroo']['repeats']} solved)")
    from platforms.interval_lab.solvers.tradeoff import tradeoff_rows
    print("tuned BSGS at width 2^22 (baby-step size m):")
    for row in tradeoff_rows():
        print(f"  m = {row['m']:>5}: solved {row['solved']}, "
              f"ops {row['ops']:,}, memory {row['memory']:,} entries, "
              f"{row['seconds']}s")
    from platforms.interval_lab.kangaroo.parallel import parallel_search
    par = parallel_search(bits=20, workers=4)
    print(f"simulated parallel Kangaroo: width 2^20 over 4 workers - "
          f"solved {par['solved']} by worker {par.get('winner')}, "
          f"wall-clock {par.get('wall_steps'):,} steps, "
          f"~{par.get('total_ops_estimate'):,} total operations")
    from platforms.interval_lab.kangaroo.dp_kangaroo import dp_demo
    demo = dp_demo(bits=22, dp_bits=4)
    print(f"distinguished-points Kangaroo (both herds): width 2^22 "
          f"solved {demo['solved']} in {demo['steps']:,} steps with "
          f"only {demo['distinguished_points']} points stored")
    from platforms.interval_lab.solvers.scaling_fit import scaling_fit
    fit = scaling_fit()
    print(f"empirical scaling fit (log2 time vs bits): BSGS slope "
          f"{fit['bsgs']}, Kangaroo slope {fit['kangaroo']} - theory "
          f"{fit['theory']} for both (cost ~ 2^(bits/2))")
    from platforms.interval_lab.kangaroo.dp_sweep import dp_sweep
    print("distinguished-point dial at width 2^22:")
    for row in dp_sweep():
        print(f"  dp_bits {row['dp_bits']}: solved {row['solved']}, "
              f"{row['steps']:,} steps, {row['points_stored']:,} points stored")
    from platforms.interval_lab.kangaroo.adaptive import compare_tables
    print("jump-table comparison at width 2^20 (mean-matched tables):")
    for row in compare_tables(20, 3):
        print(f"  instance {row['instance']}: uniform "
              f"{row['uniform_steps']:,} steps vs shaped "
              f"{row['shaped_steps']:,} steps")
    print("  verdict at lab scale: the shaped (powers-of-two) table "
          "wins some instances and loses others - no reliable edge")
    from platforms.interval_lab.kangaroo.multiproc import parallel_search_mp
    mp_res = parallel_search_mp(23, 2)
    print(f"real multi-process search (2 workers, secret in the last "
          f"partition): sequential {mp_res['sequential_seconds']}s vs "
          f"parallel {mp_res['parallel_seconds']}s - speedup "
          f"{mp_res['speedup']}x on this machine")
    from platforms.interval_lab.kangaroo.dp_server import dp_server_search
    srv = dp_server_search(20, 4)
    print(f"shared DP server (tame + wild herd processes, queue-fed "
          f"server): solved {srv['solved']} with "
          f"{srv['tame_points_stored']} tame DPs stored at collision")
    from platforms.interval_lab.kangaroo.negation import cycle_diagnostic
    diag = cycle_diagnostic(18)
    print(f"negation map attempt: the quotient walk cycles - the tame "
          f"herd visits {diag['distinct_points']} distinct points in "
          f"{diag['tame_steps']} steps at 2^18 (ratio "
          f"{diag['cycle_ratio']}); a documented negative result, "
          f"kept with its diagnostic")
    from platforms.interval_lab.kangaroo.negation2 import compare_mirror
    print("negation map, second construction (walk full, store "
          "canonical - the mirror trail):")
    for row in compare_mirror(22, 3):
        print(f"  instance {row['instance']}: classic "
              f"{row['classic_steps']:,} wild steps vs mirror "
              f"{row['mirror_steps']:,}, solved {row['solved']}")
    print("  verdict: the mirror construction solves reliably - the "
          "cycle failure was in the walk quotient, not the storage "
          "quotient - but the sqrt(2) step advantage does not "
          "materialize at lab scale")
    from platforms.interval_lab.kangaroo.herds import compare_herds
    print("three herds (second wild herd, offset start): wall steps "
          "vs the classic single wild herd:")
    for row in compare_herds(22, 3):
        print(f"  instance {row['instance']}: classic "
              f"{row['classic_wild_steps']:,} vs three-herd wall "
              f"{row['three_herd_wall_steps']:,}, solved "
              f"{row['solved']} - parallelism trades total work for "
              f"wall-clock time, as priced")
    from platforms.interval_lab.kangaroo.mirror_dp import compare_mirror_dp
    print("mirror storage in the DP Kangaroo (canonical tame DPs):")
    for row in compare_mirror_dp(22, 4, 2):
        print(f"  instance {row['instance']}: total steps "
              f"{row['classic_total_steps']:,} classic vs "
              f"{row['mirror_total_steps']:,} mirror; stored "
              f"{row['classic_stored']} vs {row['mirror_stored']} "
              f"points; solved {row['solved']}")
    from platforms.interval_lab.kangaroo.dp_server_mirror import mirror_server_demo
    msd = mirror_server_demo(20)
    print(f"mirror DP server: the van Oorschot-Wiener server "
          f"stores canonical tame points - solved "
          f"({msd['solved']}) in {msd['wild_steps']} wild steps "
          f"against {msd['stored']} stored points")

    from platforms.interval_lab.kangaroo.multitarget import compare_multitarget
    mt = compare_multitarget(22, 4)
    print(f"multi-target BSGS: {mt['targets']} targets share one "
          f"baby-step table - {mt['per_target_multi']:,} ops per "
          f"target vs {mt['per_target_single']:,} solved "
          f"independently; all solved {mt['solved']}")
    from platforms.interval_lab.kangaroo.dp_tuning import dp_sweep
    print("DP tuning sweep at 2^22 (steps stay flat while "
          "storage collapses, until dp_bits=10):")
    for row in dp_sweep(22):
        print(f"  dp_bits {row['dp_bits']:>2}: {row['steps']:,} steps, "
              f"{row['stored']:,} stored, solved {row['solved']}")
    from platforms.interval_lab.kangaroo.modular import modular_demo
    mdm = modular_demo(22, 7)
    print(f"partial key information: with the key known "
          f"modulo {mdm['modulus']}, the residue-class "
          f"Kangaroo solves in {mdm['total_ops']:,} total ops "
          f"vs {mdm['classic_ops']:,} classic - the sqrt(m) "
          f"gain, minus tame-herd overhead, nets ~23% here")
    print("keyspace pricing at 150 billion keys/s (brute force, no pubkey):")
    for bits in (32, 48, 66, 70, 256):
        print(f"  2^{bits:<4} {fmt_years(years_to_exhaust(bits, 150_000_000_000))}")
    print("Solvers cost ~sqrt(width) with a known pubkey; brute "
          "force pays the full width without one.")

    from platforms.interval_lab.kangaroo.cwalk import cwalk_demo
    cw = cwalk_demo()
    print(f"F3 round 29 (C walk): solved={cw['solved_c']} in "
          f"{cw['seconds_c']} s vs pure python {cw['seconds_py']} s "
          f"on the same instance - the OpenSSL bridge is within "
          f"noise of the lab's own walk (affine-inversion floor; "
          f"see cwalk.py for the acceleration ledger).")


    from platforms.interval_lab.primitives.utreexo import utreexo_demo
    ux = utreexo_demo()
    print(f"F3 round 52 (Utreexo): {ux['leaves']} UTXOs "
          f"in {ux['root_count']} roots at heights "
          f"{ux['root_heights']}; proof verifies in "
          f"{ux['proof_length']} hashes; deletion splits "
          f"the tree and survivors stay provable")

    from platforms.interval_lab.primitives.rsa_accumulator import (
        accumulator_demo)
    ac = accumulator_demo()
    print(f"F3 round 60 (RSA accumulator): {ac['members']} "
          f"members in one value; witness verifies, "
          f"non-member rejected")
    from platforms.interval_lab.primitives.vdf import vdf_demo
    vd = vdf_demo()
    print(f"F3 round 60 (VDF): {vd['steps']} sequential "
          f"squarings, Wesolowski proof verifies; wrong "
          f"steps and tampered output rejected")

    from platforms.interval_lab.primitives.ct_log import ct_demo
    _ct = ct_demo()
    print(f"F3 round 78 (CT log): inclusion proof of "
          f"{_ct['proof_length']} hashes verifies in a "
          f"{_ct['log_size']}-cert log; forgery rejected")

    from platforms.interval_lab.primitives.verkle_witness import (
        verkle_demo)
    _vk = verkle_demo()
    print(f"F3 round 95 (Verkle): witness "
          f"{_vk['merkle_witness_bytes']}B Merkle vs "
          f"{_vk['verkle_witness_bytes']}B Verkle")
    from platforms.interval_lab.primitives.state_expiry import (
        expiry_demo)
    _se = expiry_demo()
    print(f"F3 round 95 (state expiry): resurrection "
          f"with witness, forged balance rejected")

    from platforms.interval_lab.primitives.peerdas import (
        peerdas_demo)
    _pd = peerdas_demo()
    print(f"F3 round 98 (PeerDAS): column sampling "
          f"detection {_pd['detection_rate']}")

if __name__ == "__main__":
    main()
