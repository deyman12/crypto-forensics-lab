"""Calibrating the agent model against the aggregate model.

Round 13's honest discrepancy (agent 13.9% saved vs aggregate
39.7%) gets the scientific treatment here: grid-search the two
agent parameters that have aggregate counterparts - sweeper
intensity and owner reaction delay - and find where the agent
model reproduces the aggregate scenario-A outcome. The lesson
is not that one model is wrong; it is that an uncalibrated
agent model's headline number is meaningless, and calibration
is a procedure, not a vibe.
"""
from platforms.adversarial_econ.disclosure_race.agents import run_agents
from platforms.adversarial_econ.disclosure_race.scenarios import summarize_scenarios

CAPACITIES = (10, 20, 35, 55)
DELAY_MEANS = (7, 14, 21, 35)


def calibrate(n_wallets=1000) -> dict:
    summaries = summarize_scenarios(runs=8)
    key_a = next(k for k in summaries if k.startswith("A"))
    target = summaries[key_a]["saved_pct"]
    grid = {}
    best = None
    for cap in CAPACITIES:
        for delay in DELAY_MEANS:
            out = run_agents(n_wallets=n_wallets,
                             sweeper_capacity_per_day=cap,
                             owner_delay_mean=delay, owner_delay_std=10,
                             seed=5)
            grid[(cap, delay)] = out["saved_pct"]
            err = abs(out["saved_pct"] - target)
            if best is None or err < best[2]:
                best = (cap, delay, err, out["saved_pct"])
    return {"target_saved": target, "grid": grid,
            "best": {"capacity": best[0], "delay_mean": best[1],
                     "error_points": round(best[2], 1),
                     "saved_pct": best[3]}}
