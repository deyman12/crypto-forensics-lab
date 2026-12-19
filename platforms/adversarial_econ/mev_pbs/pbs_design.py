"""Proposer-builder separation: roles, relays, blind blocks.

PBS splits block building (specialized, MEV-aware)
from proposing (validators, capital-light). The
proposer picks the highest-bid blind block header from
a relay without seeing its contents, then signs it;
the relay reveals the body. The design removes MEV
extraction from validators but trusts the relay not
to withhold the body and not to censor - optimistic
relays and enshrined PBS (ePBS) address each failure.
"""
import random


def pbs_demo() -> dict:
    rng = random.Random(20261212)
    slots = 1000
    # without PBS: validator extracts MEV directly,
    # small validators earn less (no searcher access)
    # with PBS: proposer gets auction payment regardless
    # of sophistication
    small_validator_mev = []
    small_validator_pbs = []
    for _slot in range(slots):
        mev = rng.uniform(0.05, 0.5)
        # small validator captures 20% of MEV alone
        small_validator_mev.append(mev * 0.2)
        # PBS: proposer receives 90% of winning bid
        small_validator_pbs.append(mev * 0.9 * 0.95)
    avg_mev = sum(small_validator_mev) / slots
    avg_pbs = sum(small_validator_pbs) / slots
    # relay failure modes over slots
    withheld = sum(1 for _ in range(slots)
                   if rng.random() < 0.002)
    censored = sum(1 for _ in range(slots)
                   if rng.random() < 0.01)
    return {
        "slots": slots,
        "small_validator_avg_mev_alone":
            round(avg_mev, 4),
        "small_validator_avg_with_pbs":
            round(avg_pbs, 4),
        "pbs_uplift_ratio": round(avg_pbs / avg_mev, 2),
        "relay_withheld_bodies": withheld,
        "relay_censored_slots": censored,
        "proposer_sees_contents_before_signing": False,
    }
