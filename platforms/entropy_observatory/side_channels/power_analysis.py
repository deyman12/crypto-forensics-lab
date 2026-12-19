"""Differential power analysis: correlation finds the key.

Smartcard power consumption correlates with the
Hamming weight of intermediate values. DPA collects
traces for known inputs, predicts the intermediate
under each key guess, and the correct guess shows
peak correlation. Masking - splitting secrets into
random shares - breaks the first-order correlation.
Simulated traces: power = hamming weight of
(input XOR key) plus noise.
"""
import random
import statistics

SECRET_KEY = 0xA5


def hamming_weight(byte: int) -> int:
    return bin(byte).count("1")


def collect_traces(n: int, rng: random.Random,
                   masked: bool = False):
    traces = []
    for _ in range(n):
        plaintext = rng.randrange(256)
        intermediate = plaintext ^ SECRET_KEY
        if masked:
            mask = rng.randrange(256)
            power = (hamming_weight(intermediate ^ mask)
                     + rng.gauss(0, 1.5))
        else:
            power = (hamming_weight(intermediate)
                     + rng.gauss(0, 1.5))
        traces.append((plaintext, power))
    return traces


def correlation(xs: list, ys: list) -> float:
    mx, my = statistics.mean(xs), statistics.mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = (sum((x - mx) ** 2 for x in xs)
           * sum((y - my) ** 2 for y in ys)) ** 0.5
    return num / den if den else 0.0


def dpa_attack(traces: list) -> int:
    best_key, best_corr = None, -2.0
    powers = [p for _, p in traces]
    for guess in range(256):
        predicted = [hamming_weight(pt ^ guess)
                     for pt, _ in traces]
        corr = correlation(predicted, powers)
        if corr > best_corr:
            best_key, best_corr = guess, corr
    return best_key


def power_demo() -> dict:
    rng = random.Random(9)
    traces = collect_traces(2000, rng)
    recovered = dpa_attack(traces)
    masked_traces = collect_traces(2000, rng, masked=True)
    recovered_masked = dpa_attack(masked_traces)
    return {
        "traces": 2000,
        "recovered_key": recovered,
        "attack_works": recovered == SECRET_KEY,
        "masked_recovered": recovered_masked,
        "masking_defends": recovered_masked != SECRET_KEY,
    }
