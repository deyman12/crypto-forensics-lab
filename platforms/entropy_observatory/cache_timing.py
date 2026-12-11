"""Cache timing side channels: secrets leak through speed.

Table-based AES touches memory indexed by key bytes;
whether a cache line is already loaded changes timing
measurably. Flush+Reload and Prime+Probe turn that
into key recovery from a co-resident process. The
defense is constant-time code: no secret-dependent
branches or memory accesses. Simulated here: a leaky
lookup whose timing depends on the secret nibble, and
recovery by averaging noisy measurements.
"""
import random
import statistics

SECRET_NIBBLE = 11


def leaky_timing(secret: int, guess: int,
                 rng: random.Random) -> float:
    base = 100.0
    # cache hit when guess touches same line as secret
    if guess == secret:
        base -= 30.0
    return base + rng.gauss(0, 8)


def constant_time_timing(secret: int, guess: int,
                         rng: random.Random) -> float:
    return 100.0 + rng.gauss(0, 8)


def recover(timing_fn, rng: random.Random) -> int:
    averages = []
    for guess in range(16):
        samples = [timing_fn(SECRET_NIBBLE, guess, rng)
                   for _ in range(200)]
        averages.append(statistics.mean(samples))
    return min(range(16), key=lambda g: averages[g])


def cache_timing_demo() -> dict:
    rng = random.Random(1)
    recovered_leaky = recover(leaky_timing, rng)
    recovered_ct = recover(constant_time_timing, rng)
    return {
        "secret_nibble": SECRET_NIBBLE,
        "leaky_recovered": recovered_leaky,
        "leaky_attack_works": recovered_leaky == SECRET_NIBBLE,
        "constant_time_recovered": recovered_ct,
        "constant_time_defends":
            recovered_ct != SECRET_NIBBLE,
    }
