"""Disclosure-race sensitivity sweep.

Varies the two parameters a response team actually controls or
fears - the dormant (unreachable) owner fraction and the patch
delay - and records the saved share for each combination.
"""
import random
import sys

from labcore import ROOT

sys.path.insert(0, str(ROOT / "experiments" / "16-disclosure-race"))
import disclosure_race as _dr  # noqa: E402


def saved_share(dormant_fraction: float, patch_delay_days: int,
                runs: int = 6, seed: int = 7) -> float:
    old = _dr.DORMANT_FRACTION
    _dr.DORMANT_FRACTION = dormant_fraction
    try:
        cfg = dict(sweep_from=90, quiet_until=None, owners_from=90,
                   patch_from=90 + patch_delay_days)
        rng = random.Random(seed)
        saved = 0
        for _ in range(runs):
            _, s, _, _ = _dr.run_scenario(cfg, rng)
            saved += s
        return round(100 * (saved / runs) / _dr.N_WALLETS, 1)
    finally:
        _dr.DORMANT_FRACTION = old


def sweep(dormant_values=(0.2, 0.4, 0.6), delay_values=(0, 15, 30, 60),
          runs: int = 6) -> dict:
    return {
        dormant: {delay: saved_share(dormant, delay, runs=runs)
                  for delay in delay_values}
        for dormant in dormant_values
    }
