"""Lightning penalty economics: why old states stay buried.

Broadcasting a revoked commitment is a bet: if nobody
notices during the to_self_delay window, the cheater
keeps the old, larger balance; if the counterparty or a
watchtower notices, the revocation key sweeps the
cheater's entire channel balance. The bet's expected
value is analytic: with per-block detection probability
p over D delay blocks, P_detect = 1 - (1-p)^D, and
EV = (1-P_detect) * gain - P_detect * stake. Break-even
detection is gain / (gain + stake) - for a cheater
risking their whole balance to steal a fraction of it,
even modest watchtower coverage makes the bet negative,
which is the actual security argument of the Lightning
Network: not that cheating is impossible, but that it is
a bad bet under any plausible monitoring.
"""
import random


def detection_probability(p_per_block: float,
                          delay_blocks: int) -> float:
    return 1 - (1 - p_per_block) ** delay_blocks


def cheat_ev(gain_sat: int, stake_sat: int,
             p_per_block: float, delay_blocks: int) -> dict:
    p_detect = detection_probability(p_per_block,
                                     delay_blocks)
    ev = (1 - p_detect) * gain_sat - p_detect * stake_sat
    return {
        "p_detect": round(p_detect, 4),
        "ev_sat": round(ev),
        "breakeven_p_detect": round(
            gain_sat / (gain_sat + stake_sat), 4),
    }


def simulate(gain_sat: int, stake_sat: int,
             p_per_block: float, delay_blocks: int,
             trials: int = 20000, seed: int = 42) -> float:
    rng = random.Random(seed)
    total = 0
    for _ in range(trials):
        caught = any(rng.random() < p_per_block
                     for _ in range(delay_blocks))
        total += -stake_sat if caught else gain_sat
    return total / trials


def lightning_penalty_demo() -> dict:
    # cheater risks 400k sat of their own balance to claw
    # back 100k sat from an old state
    gain, stake = 100_000, 400_000
    scenarios = {}
    for label, p, delay in (
            ("no_watchtower_p0.001_D144", 0.001, 144),
            ("casual_monitor_p0.01_D144", 0.01, 144),
            ("watchtower_p0.05_D144", 0.05, 144),
            ("watchtower_p0.05_D720", 0.05, 720)):
        scenarios[label] = cheat_ev(gain, stake, p, delay)
    sim = simulate(gain, stake, 0.01, 144)
    return {
        "gain_sat": gain,
        "stake_sat": stake,
        "scenarios": scenarios,
        "simulation_ev_casual_monitor": round(sim),
        "analytic_ev_casual_monitor":
            scenarios["casual_monitor_p0.01_D144"]["ev_sat"],
    }
