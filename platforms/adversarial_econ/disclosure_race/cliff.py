"""The intervention cliff: passive saved share by day.

Round 22 showed a day-90 intervention at 50% coverage saves
40.4% of the passive segment and a day-150 intervention
saves 2.7%. This module sweeps the day between them to find
where the value collapses, the cliff edge a disclosure
planner actually needs.
"""
from platforms.adversarial_econ.disclosure_race.passive import run_passive_intervention


def timing_curve(coverage=0.5, days=(90, 100, 110, 120, 130, 140, 150),
                 **kwargs) -> list:
    return [{"day": d,
             "passive_saved_pct": run_passive_intervention(
                 coverage=coverage, intervention_day=d,
                 **kwargs)["passive_saved_pct"]}
            for d in days]
