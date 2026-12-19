"""Single-table 8-bit LUT, full 256-input verification - Round 158.

Round 157 proved the corrected single-table 8-bit LUT
feasible on a 12-input subset only: baseline 11/12 (not
feasible), corrected 12/12 (feasible). The construction
here is the exact Round 157 one, same seed, same key:
N = 2048, spacing 8, radius 3, input scale 2^23,
half-unit offset 2^22, output scale 2^23, DIM = 64,
gadget BG = 256, 4 levels, fixed seed 20261220. The
table is square mod 256.

This module does three things:

1. An exact plaintext window-geometry check for all
   256 inputs. For each input the ciphertext is built,
   the error-feedback rotation amounts are summed, and
   the landed coefficient index is computed exactly
   (the rotation error diagnostic is exact integer
   arithmetic over units of 2^-20, so the landed index
   is exact). The landed index must fall inside the
   input's own window [8v + 1, 8v + 7]; indices that
   are multiples of 8 are gaps (the test polynomial
   holds 0 there), and any other window is a
   neighbour. No bootstrap is involved, so this check
   is cheap.

2. The live full sweep itself is NOT run by the demo:
   256 corrected bootstraps at ~31 s each take about
   2.2 hours, so the sweep runs as time-boxed stages
   outside the demo, each stage writing its results
   to a stage file, and the consolidated results are
   shipped in tfhe_lut8_full256_results.json next to
   this module. The demo loads that file and reports
   its exact counts.

3. A live control of 8 fixed inputs (0, 1, 127, 128,
   254, 255, 42, 200) through the corrected bootstrap,
   about 4 minutes, so the demo itself still exercises
   the live path and can catch a stale or broken
   shipped file.

If any input fails, the failing inputs and the failure
mode (gap vs neighbour window) are reported as a
negative result; nothing is forced to pass. The demo
is deterministic: fixed seed 20261220, no unseeded
randomness. The cyclic garbage collector is disabled
while bootstrapping, as in Rounds 155-157.
"""

import gc
import json
import os
import random
import time

from platforms.signature_forensics.tfhe_n1024 import (
    _lwe_decode_phase, _lwe_encrypt_phase)
from platforms.signature_forensics.round_157.tfhe_n2048 import (
    SEED, _bootstrap_corrected, _correct_keygen,
    _make_test_poly, _prep_bk_ntt, _rotation_error_corrected)

LUT8 = [(v * v) % 256 for v in range(256)]
SPACING = 8
RADIUS = 3
IN_SCALE = 1 << 23
HALF_UNIT = 1 << 22
OUT_SCALE = 1 << 23
DIM = 64
CONTROL_INPUTS = (0, 1, 127, 128, 254, 255, 42, 200)
RESULTS_FILENAME = "tfhe_lut8_full256_results.json"


def _results_path():
    """Path of the shipped consolidated sweep results,
    next to this module."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        RESULTS_FILENAME)


def _test_poly():
    return _make_test_poly(LUT8, spacing=SPACING, radius=RADIUS,
                           out_scale=OUT_SCALE)


def _encrypt_input(rng, secret, value):
    """LWE encryption of one LUT8 input on the 2^23
    grid with the half-unit offset."""
    return _lwe_encrypt_phase(rng, secret,
                              value * IN_SCALE + HALF_UNIT)


def _window_of(landed):
    """Window index holding coefficient `landed`, or
    None when it is a gap index (a multiple of 8, where
    the test polynomial holds 0). Windows tile the ring
    as [8w + 1, 8w + 7]."""
    if landed % SPACING == 0:
        return None
    return (landed - 1) // SPACING


def geometry_check():
    """Exact plaintext window-geometry check for all
    256 inputs. Returns (correct, trials, failures)
    where each failure is {"input": v, "landed": idx,
    "mode": "gap" | "neighbour", "window": w | None}.
    Cheap and exact: no bootstrap is run."""
    rng, secret, _, _ = _correct_keygen(SEED, dim=DIM,
                                        with_bk=False)
    correct = 0
    failures = []
    for value in range(256):
        ct = _encrypt_input(rng, secret, value)
        err = _rotation_error_corrected(secret, ct)
        centre = SPACING * value + SPACING // 2
        landed = int(round(centre - err)) % 2048
        window = _window_of(landed)
        if window == value:
            correct += 1
        elif window is None:
            failures.append({"input": value, "landed": landed,
                             "mode": "gap", "window": None})
        else:
            failures.append({"input": value, "landed": landed,
                             "mode": "neighbour",
                             "window": window})
    return correct, 256, failures


def live_trial(secret, ring_secret, bk_ntt, rng, test_poly,
               value):
    """One live corrected-bootstrap LUT8 trial.
    Returns (correct, got, seconds)."""
    ct = _encrypt_input(rng, secret, value)
    start = time.perf_counter()
    out = _bootstrap_corrected(secret, ring_secret, bk_ntt,
                               ct, test_poly)
    seconds = time.perf_counter() - start
    got = _lwe_decode_phase(secret, out, scale=OUT_SCALE)
    return got == LUT8[value], got, seconds


def live_control():
    """Live control: the 8 fixed inputs through the
    corrected bootstrap, on the shared Round 157 key.
    Returns (correct, trials, per-input seconds)."""
    rng, secret, ring_secret, bk = _correct_keygen(
        SEED, dim=DIM)
    bk_ntt = _prep_bk_ntt(bk)
    test_poly = _test_poly()
    correct = 0
    seconds = []
    for value in CONTROL_INPUTS:
        ok, _, secs = live_trial(secret, ring_secret, bk_ntt,
                                 rng, test_poly, value)
        seconds.append(round(secs, 1))
        if ok:
            correct += 1
    return correct, len(CONTROL_INPUTS), seconds


def load_shipped_results():
    """Load the consolidated stage sweep shipped with
    this module. Returns the parsed JSON dict."""
    with open(_results_path(), "r", encoding="utf-8") as fh:
        return json.load(fh)


def tfhe_lut8_full256_demo() -> dict:
    """Full-256 verification of the corrected
    single-table 8-bit LUT: live control of 8 inputs,
    exact plaintext geometry for all 256, and the
    shipped 256-input live sweep counts. Fast: it does
    NOT re-run all 256 bootstraps."""
    t0 = time.time()
    gc.disable()
    try:
        control_correct, control_trials, _ = live_control()
        geo_correct, geo_trials, geo_failures = geometry_check()
        shipped = load_shipped_results()
        results = shipped["results"]
        correct = sum(1 for entry in results.values()
                      if entry["correct"])
        trials = len(results)
        failed = sorted(int(v) for v, entry in results.items()
                        if not entry["correct"])
        failures = [{"input": int(v),
                     "got": results[v]["got"],
                     "want": LUT8[int(v)],
                     "mode": results[v].get("mode")}
                    for v in failed]
        return {
            "lut8_full256_correct": correct,
            "lut8_full256_trials": trials,
            "lut8_full256_feasible": correct == 256,
            "lut8_full256_failed_inputs": failed,
            "lut8_full256_failures": failures,
            "lut8_full256_geometry_correct": geo_correct,
            "lut8_full256_geometry_trials": geo_trials,
            "lut8_full256_geometry_failures": geo_failures,
            "lut8_full256_live_control_correct": control_correct,
            "lut8_full256_live_control_trials": control_trials,
            "lut8_full256_sweep_seconds_total": float(
                shipped["sweep_seconds_total"]),
            "lut8_full256_sweep_stages": int(shipped["stages"]),
            "lut8_full256_seconds": round(time.time() - t0, 1),
        }
    finally:
        gc.enable()
