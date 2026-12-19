"""Reproducibility audit for Flagship 5's headline numbers.

The re-benchmark round's question, applied to this platform:
do the numbers quoted in earlier rounds still reproduce? The
reference values below are the ones published in Rounds 11-14;
the audit reruns each measurement and reports the drift.
Stochastic entries carry a tolerance; deterministic ones must
match exactly.
"""
from platforms.adversarial_econ.disclosure_race.agents import run_agents
from platforms.adversarial_econ.disclosure_race.calibrate import calibrate
from platforms.adversarial_econ.disclosure_race.scenarios import summarize_scenarios
from platforms.adversarial_econ.disclosure_race.sweep import sweep

REFERENCES = (
    # (label, reference value, tolerance in points)
    ("scenario A saved %", 39.7, 3.0),
    ("scenario B saved %", 15.8, 3.0),
    ("sweep dormant 20% / delay 0 saved %", 53.1, 4.0),
    ("sweep dormant 60% / delay 60 saved %", 4.0, 3.0),
    ("agent model (uncalibrated) saved %", 13.9, 4.0),
)


def recheck() -> list:
    summaries = summarize_scenarios(runs=8)
    by_key = {k[0]: v for k, v in summaries.items()}
    grid = sweep(runs=6)
    agents = run_agents()
    measured = {
        "scenario A saved %": by_key["A"]["saved_pct"],
        "scenario B saved %": by_key["B"]["saved_pct"],
        "sweep dormant 20% / delay 0 saved %": grid[0.2][0],
        "sweep dormant 60% / delay 60 saved %": grid[0.6][60],
        "agent model (uncalibrated) saved %": agents["saved_pct"],
    }
    rows = []
    for label, ref, tol in REFERENCES:
        value = measured[label]
        rows.append({"label": label, "reference": ref, "measured": value,
                     "drift": round(value - ref, 1),
                     "within_tolerance": abs(value - ref) <= tol})
    return rows
