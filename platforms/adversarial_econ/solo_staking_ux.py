"""Solo staking UX: setup cost, failure modes, and DVT.

Solo staking is the decentralization backbone, but
its UX is hard: key generation, client setup,
monitoring, upgrades, and slashing risk from
downtime or double-signing. Distributed validator
technology (DVT) splits one validator's key across
several operators, so one operator's failure does
not slash or stall the validator. This model scores
setup burden and liveness across solo, pooled, and
DVT configurations.
"""
import random


def solo_staking_ux_demo() -> dict:
    rng = random.Random(20261213)
    # setup steps and failure modes per configuration
    configs = {
        "solo": {"setup_steps": 14, "downtime_risk": 0.05,
                 "slashing_risk": 0.002, "apr_pct": 4.5},
        "pooled": {"setup_steps": 2, "downtime_risk": 0.01,
                   "slashing_risk": 0.001, "apr_pct": 4.0},
        "dvt_4_of_7": {"setup_steps": 6,
                       "downtime_risk": 0.005,
                       "slashing_risk": 0.0005,
                       "apr_pct": 4.3},
    }
    # expected downtime per year from monthly risk
    results = {}
    for name, cfg in configs.items():
        downtime_days = round(
            365 * cfg["downtime_risk"] / 30, 2)
        results[name] = {
            "setup_steps": cfg["setup_steps"],
            "downtime_days_per_year": downtime_days,
            "annual_slashing_probability_pct":
                round(cfg["slashing_risk"] * 100, 2),
            "apr_pct": cfg["apr_pct"],
        }
    return {
        "configurations": results,
        "dvt_threshold": "4-of-7 operators",
        "dvt_liveness": "tolerates 3 operator failures",
    }
