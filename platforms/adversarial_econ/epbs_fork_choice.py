"""ePBS fork choice: payload timeliness and reorg resistance.

In enshrined PBS the fork choice rule must handle
late payloads: a block whose payload arrives late
loses the fork-choice boost, so attesters build on
the parent instead and the late block can be
reorged. The payload timeliness committee (PTC)
votes on timeliness, and the boost is worth 40% of
committee weight. This model simulates fork choice
outcomes for timely vs late payloads.
"""
import random

PTC_SIZE = 128
PTC_THRESHOLD = 85
BOOST_FRACTION = 0.4


def epbs_fork_choice_demo() -> dict:
    rng = random.Random(20261212)
    slots = 1000
    # timely payload: PTC votes yes, block gets boost
    # and survives; late payload: no boost, next
    # proposer can reorg it
    timely_survived = 0
    timely_total = 0
    late_reorged = 0
    late_total = 0
    for _ in range(slots):
        on_time = rng.random() < 0.98
        honesty = 0.99 if on_time else 0.30
        votes = sum(1 for _ in range(PTC_SIZE)
                    if rng.random() < honesty)
        timely = votes >= PTC_THRESHOLD
        if on_time:
            timely_total += 1
            if timely:
                timely_survived += 1
        else:
            late_total += 1
            if not timely:
                late_reorged += 1
    return {
        "slots": slots,
        "timely_blocks": timely_total,
        "timely_blocks_survived": timely_survived,
        "late_blocks": late_total,
        "late_blocks_reorged": late_reorged,
        "ptc_threshold": PTC_THRESHOLD,
        "fork_choice_boost_fraction": BOOST_FRACTION,
    }
