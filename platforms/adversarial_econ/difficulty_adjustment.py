"""Proof-of-work difficulty adjustment: the thermostat.

Every 2016 blocks Bitcoin retargets difficulty so
blocks average 10 minutes: new = old * (actual time /
target time), clamped to 4x either way. Hashrate
shocks self-correct within one epoch; the clamp and
the epoch length are why sudden miner exits cause
slow blocks for weeks, not forever.
"""
TARGET_EPOCH_SECONDS = 2016 * 600


def retarget(old_difficulty: float,
             epoch_seconds: float) -> float:
    ratio = TARGET_EPOCH_SECONDS / epoch_seconds
    ratio = max(0.25, min(4.0, ratio))
    return old_difficulty * ratio


def simulate(hashrate_multipliers: list) -> list:
    difficulty = 1.0
    block_times = []
    for multiplier in hashrate_multipliers:
        # block time scales with difficulty / hashrate
        block_time = 600 * difficulty / multiplier
        block_times.append(round(block_time))
        difficulty = retarget(
            difficulty, block_time * 2016)
    return block_times


def difficulty_demo() -> dict:
    # hashrate doubles, then halves below original
    times = simulate([1.0, 2.0, 2.0, 0.5, 0.5])
    return {
        "block_times_seconds": times,
        "recovers_to_600": times[-1] == 600,
        "shock_epoch_fast": times[1] == 300,
        "clamp_factor": 4,
    }
