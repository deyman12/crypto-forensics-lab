"""Enshrined PBS: protocol-level proposer-builder separation.

Relay-based PBS trusts a relay not to withhold the
block body or censor builders. Enshrined PBS (ePBS)
moves the mechanism into the protocol: the proposer
commits to the highest builder bid on-chain, a
payload timeliness committee (PTC) attests whether
the payload arrived on time, and builder payment is
enforced by the protocol. A late or missing payload
costs the proposer the fork-choice boost - no trusted
relay needed.
"""
import random

PTC_SIZE = 128
PTC_THRESHOLD = 85  # attestations needed for timely


def enshrined_pbs_demo() -> dict:
    rng = random.Random(20261212)
    slots = 1000
    # relay PBS: relay withholds body in 0.2% of slots
    relay_withheld = sum(1 for _ in range(slots)
                         if rng.random() < 0.002)
    # ePBS: proposer commits on-chain; PTC votes timely
    # with 99% per-member honesty
    ptc_timely = 0
    ptc_late_penalized = 0
    for _ in range(slots):
        # payload arrives on time in 98% of slots;
        # late payloads lose most PTC votes
        on_time = rng.random() < 0.98
        honesty = 0.99 if on_time else 0.30
        votes = sum(1 for _ in range(PTC_SIZE)
                    if rng.random() < honesty)
        if votes >= PTC_THRESHOLD:
            ptc_timely += 1
        else:
            ptc_late_penalized += 1
    # builder payment enforced: proposer cannot steal
    # the bid; in relay PBS a malicious relay could
    # extract it
    return {
        "slots": slots,
        "relay_pbs_withheld_bodies": relay_withheld,
        "epbs_ptc_timely_slots": ptc_timely,
        "epbs_ptc_late_penalized": ptc_late_penalized,
        "ptc_size": PTC_SIZE,
        "ptc_threshold": PTC_THRESHOLD,
        "trusted_relay_needed": False,
        "builder_payment_enforced": True,
    }
