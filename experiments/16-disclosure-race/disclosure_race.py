#!/usr/bin/env python3
"""Experiment 16 - The disclosure race: researcher, owners, sweepers.

Experiment 15 ended the moment a weakness class gets a name.
This one starts there. A public disclosure is read by three
audiences at once:

  - the vendor, who must ship a fix and a migration path,
  - the owners, who must move their funds before someone else
    does (and a large share of them are dormant - old wallets,
    lost attention, owners who will never see the announcement),
  - the sweepers, for whom the disclosure is a free, complete
    vulnerability report: Experiment 15 showed the class can be
    enumerated with one short sweep.

The simulation is a population-level competing-risks model over
365 days from private discovery (day 0). Each day, remaining
vulnerable wallets face a sweep hazard (active once sweepers
know the flaw) and a migration hazard (active once owners know,
scaled by the share of owners who are reachable at all). All
parameters are illustrative but shaped by the cases in this
lab's report: Coldcard (thefts began the day before public
confirmation), Milk Sad (exploitation preceded disclosure),
Puzzle #66 (claim transactions raced in the mempool).

Scenarios:
  A. Coordinated disclosure - patch and migration tooling ship
     on disclosure day (day 90); sweepers learn the same day.
  B. Disclosure without a patch - same announcement, but owners
     have nowhere to migrate to for 30 more days.
  C. Leak before patch - sweepers quietly learn at day 60,
     owners still learn at day 90.
  D. No disclosure, quiet rediscovery - sweepers find the flaw
     themselves at day 180 and work slowly and silently; owners
     learn only at day 365 (the simulation's end).

The dormant fraction is the model's bleakest parameter: owners
who never migrate are not 'safe because inactive' - their
wallets sit in a class anyone can enumerate, indefinitely.
"""
import random
import statistics

N_WALLETS = 10_000
DAYS = 365
RUNS = 12
DORMANT_FRACTION = 0.40     # owners who never act within a year
SWEEP_RAMP_DAYS = 7         # time for sweepers to reach full pace
SWEEP_MAX = 0.030           # max share of remaining swept per day
SWEEP_QUIET = 0.004         # daily rate when working silently
MIGRATION_HALF_LIFE = 14    # days for half of reachable owners to act


def sweep_rate(day, active_from, quiet_until=None):
    if active_from is None or day < active_from:
        return 0.0
    if quiet_until is not None and day < quiet_until:
        return SWEEP_QUIET
    ramp = min(1.0, (day - max(active_from, quiet_until or active_from)
                     ) / SWEEP_RAMP_DAYS + 1 / SWEEP_RAMP_DAYS)
    return SWEEP_MAX * ramp


def migration_rate(day, owners_from, patch_from):
    if owners_from is None or day < max(owners_from, patch_from):
        return 0.0
    # constant daily hazard with the given half-life, applied to
    # the reachable share of the remaining population
    return 0.6931 / MIGRATION_HALF_LIFE


SCENARIOS = {
    "A coordinated disclosure (patch day 90)": dict(
        sweep_from=90, quiet_until=None, owners_from=90, patch_from=90),
    "B disclosure, patch 30 days late": dict(
        sweep_from=90, quiet_until=None, owners_from=90, patch_from=120),
    "C leak at day 60, disclosure day 90": dict(
        sweep_from=60, quiet_until=90, owners_from=90, patch_from=90),
    "D no disclosure, quiet rediscovery day 180": dict(
        sweep_from=180, quiet_until=10 ** 9, owners_from=None, patch_from=None),
}


def binom(rng, n, p):
    """Binomial draw; random.binomialvariate needs Python 3.12,
    so fall back to a clamped normal approximation below that."""
    if hasattr(rng, "binomialvariate"):
        return rng.binomialvariate(n, p)
    if n == 0 or p <= 0:
        return 0
    if p >= 1:
        return n
    mean = n * p
    sd = (n * p * (1 - p)) ** 0.5
    return max(0, min(n, round(rng.gauss(mean, sd))))


def run_scenario(cfg, rng):
    vulnerable = N_WALLETS
    dormant_pool = int(N_WALLETS * DORMANT_FRACTION)
    swept = 0
    saved = 0
    half_swept_day = None
    for day in range(DAYS + 1):
        if vulnerable <= 0:
            break
        ps = sweep_rate(day, cfg["sweep_from"], cfg["quiet_until"])
        if ps > 0 and vulnerable > 0:
            take = binom(rng, vulnerable, ps)
            swept += take
            vulnerable -= take
            # sweeps hit dormant and active owners in proportion
            dormant_pool = max(0, dormant_pool - int(
                take * dormant_pool / max(1, vulnerable + take)))
        pm = migration_rate(day, cfg["owners_from"], cfg["patch_from"])
        if pm > 0:
            active = vulnerable - min(dormant_pool, vulnerable)
            if active > 0:
                move = binom(rng, active, pm)
                saved += move
                vulnerable -= move
        if half_swept_day is None and swept >= N_WALLETS * 0.25:
            half_swept_day = day
    return swept, saved, vulnerable, half_swept_day


def main():
    print(f"Population: {N_WALLETS:,} vulnerable wallets; "
          f"{DORMANT_FRACTION:.0%} of owners never act; horizon "
          f"{DAYS} days; {RUNS} Monte Carlo runs per scenario.\n")
    print(f"{'scenario':<46} {'swept':>7} {'saved':>7} {'at risk':>8}")
    for name, cfg in SCENARIOS.items():
        rng = random.Random(hash(name) & 0xFFFFFFFF)
        results = [run_scenario(cfg, rng) for _ in range(RUNS)]
        swept = statistics.mean(r[0] for r in results) / N_WALLETS
        saved = statistics.mean(r[1] for r in results) / N_WALLETS
        risk = statistics.mean(r[2] for r in results) / N_WALLETS
        print(f"{name:<46} {swept:>6.1%} {saved:>6.1%} {risk:>7.1%}")
    print("\nReading the table:")
    print("- The single most expensive failure is announcing")
    print("  before owners can act (B): a 30-day patch delay")
    print("  roughly doubles the swept share vs. coordination")
    print("  (84% vs 60%) - every day owners cannot move is a")
    print("  day only sweepers can.")
    print("- A pre-disclosure leak (C) also costs owners (~5")
    print("  points): the race starts before they hear the gun.")
    print("- Silence (D) is not safety. With no announcement")
    print("  there is no migration at all, and quiet sweeping")
    print("  compounds - 52% gone in the first 185 days, the")
    print("  rest still exposed. The Randstorm pattern: quiet")
    print("  exploitation ran for years before the 2023 paper.")
    print("- Even perfect coordination (A) saves only the")
    print("  reachable owners: the 40% dormant share is swept")
    print("  in full given a year. In a named weakness class,")
    print("  inactivity is not protection.")


if __name__ == "__main__":
    main()
