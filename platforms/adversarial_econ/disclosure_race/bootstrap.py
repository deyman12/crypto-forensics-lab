"""Bootstrap-style confidence intervals for headline numbers.

Round 15's audit checked that published numbers reproduce;
this module quantifies how much they should be trusted: each
figure is rerun across many seeds and reported with a
percentile 95% interval. (Strictly a Monte Carlo interval
over the model's own randomness - the honest label for what a
simulation can offer.)
"""
import random
import sys

from labcore import ROOT

from platforms.adversarial_econ.disclosure_race.agents import run_agents

sys.path.insert(0, str(ROOT / "experiments" / "16-disclosure-race"))
from disclosure_race import SCENARIOS, run_scenario, N_WALLETS  # noqa: E402


def _percentile(sorted_vals, q):
    idx = min(len(sorted_vals) - 1, max(0, int(q * len(sorted_vals))))
    return sorted_vals[idx]


def _interval(values):
    vals = sorted(values)
    return {
        "mean": round(sum(vals) / len(vals), 1),
        "ci95_low": round(_percentile(vals, 0.025), 1),
        "ci95_high": round(_percentile(vals, 0.975), 1),
        "replicates": len(vals),
    }


def scenario_a_interval(replicates: int = 40) -> dict:
    key_a = next(k for k in SCENARIOS if k.startswith("A"))
    saved = []
    for rep in range(replicates):
        rng = random.Random(50_000 + rep)
        _, s, _, _ = run_scenario(SCENARIOS[key_a], rng)
        saved.append(100 * s / N_WALLETS)
    return _interval(saved)


def agent_interval(replicates: int = 12) -> dict:
    saved = []
    for rep in range(replicates):
        out = run_agents(n_wallets=1000, seed=70_000 + rep)
        saved.append(out["saved_pct"])
    return _interval(saved)
