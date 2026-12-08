"""Disclosure-race scenarios (Experiment 16) with run summaries."""
import random
import sys

from labcore import ROOT
from labcore.stats import mean

sys.path.insert(0, str(ROOT / "experiments" / "16-disclosure-race"))
from disclosure_race import N_WALLETS, SCENARIOS, run_scenario  # noqa: E402


def summarize_scenarios(runs: int = 6) -> dict:
    out = {}
    for name, cfg in SCENARIOS.items():
        rng = random.Random(42)
        results = [run_scenario(cfg, rng) for _ in range(runs)]
        out[name] = {
            "swept_pct": round(100 * mean([r[0] for r in results]) / N_WALLETS, 1),
            "saved_pct": round(100 * mean([r[1] for r in results]) / N_WALLETS, 1),
            "at_risk_pct": round(100 * mean([r[2] for r in results]) / N_WALLETS, 1),
        }
    return out
