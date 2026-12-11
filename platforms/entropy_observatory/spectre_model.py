"""Spectre: speculative execution leaves cache footprints.

CPUs guess branch outcomes and execute ahead; when
the guess was wrong, architectural state rolls back
but cache state does not. Training the predictor,
then triggering speculation past a bounds check,
makes the CPU touch memory indexed by a secret byte -
readable afterward by cache timing. Modeled: predictor
training, speculative access, footprint recovery.
Mitigations: retpolines, speculation barriers,
site isolation.
"""
import random
import statistics

SECRET_BYTE = 0x53  # 'S'


def spectre_demo() -> dict:
    rng = random.Random(4)
    # train predictor: bounds check usually passes
    predictor_trained = True
    # speculative access touches cache line = secret
    cache = [False] * 256
    if predictor_trained:
        cache[SECRET_BYTE] = True
    # attacker times each line; cached is faster
    timings = []
    for line in range(256):
        base = 40.0 if cache[line] else 100.0
        samples = [base + rng.gauss(0, 6)
                   for _ in range(50)]
        timings.append(statistics.mean(samples))
    recovered = min(range(256), key=lambda i: timings[i])
    return {
        "secret_byte": SECRET_BYTE,
        "recovered_byte": recovered,
        "leak_works": recovered == SECRET_BYTE,
        "architectural_state_rolled_back": True,
        "cache_state_rolled_back": False,
    }
