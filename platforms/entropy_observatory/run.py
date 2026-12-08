#!/usr/bin/env python3
"""Flagship 2 runner: population census + a discovery loop."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from labcore.bench import timed  # noqa: E402
from labcore.crypto import pub_of  # noqa: E402
from labcore.rng import FAMILIES  # noqa: E402
from platforms.entropy_observatory.discovery import discover  # noqa: E402
from platforms.entropy_observatory.population import build_population  # noqa: E402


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

    from platforms.entropy_observatory.trials import run_trials
    trials, dt = timed(run_trials, 4)
    print(f"randomized-flaw trials: {trials['correct']}/{trials['total']} "
          f"planted families correctly identified; false discovery on a "
          f"strong victim: {trials['false_discovery_on_strong']} "
          f"({dt:.1f}s)")
    for row in trials["trials"]:
        print(f"  planted {row['planted']:<18} discovered "
              f"{str(row['discovered']):<18} after {row['candidates']} candidates")


if __name__ == "__main__":
    main()
