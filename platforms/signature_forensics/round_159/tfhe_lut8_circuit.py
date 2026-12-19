"""Full 8-bit circuits from verified single-table LUT8s - Round 159.

Round 158 verified the corrected single-table 8-bit
LUT 256/256 feasible at N = 2048 (spacing 8, radius 3,
seed 20261220, square table). This module builds two
complete 8-bit circuits out of that same verified
machinery - same ring, same key, same corrected
bootstrap, only the test polynomial changes:

1. The AES S-box, an 8-bit -> 8-bit permutation,
   evaluated with ONE corrected LUT8 bootstrap per
   input. All 256 inputs are verified live through a
   restart-safe staged sweep (32 stages x 8 inputs),
   same pattern as the Round 158 LUT8 sweep. The
   S-box table is computed here from the GF(2^8)
   inversion plus the standard affine transform and
   checked against the known first row, so no
   transcribed table can silently drift.

2. An 8-bit adder with carry propagation. Each bit
   stage is one LUT8 bootstrap mapping the triple
   (a_i, b_i, carry_in) - packed as the 3-bit index
   a_i + 2*b_i + 4*carry_in - to (sum_bit, carry_out)
   packed as sum_bit + 2*carry_out. The carry
   propagates in plaintext between stages: each
   stage's packed output is decoded, its carry bit
   feeds the next stage's index, and the next index
   is freshly encrypted. That is the honest scope of
   this circuit - the carry is not carried as an
   encrypted value between bootstraps, and no claim
   is made otherwise. Verified over 8 defined pairs
   (edge cases 0+0, 255+1, 255+255, 127+128 plus
   four fixed-seed random pairs), 8 bootstraps per
   pair, 64 bootstraps total, staged as 8 stages x 8.

Ring note. The task named tfhe_n4096 as the import
source, but every quantitative constraint in the
task - spacing 8, radius 3, seed 20261220, ~35 s
per bootstrap, 8 live-control bootstraps inside a
~5 min demo - is the N = 2048 machinery that Round
158 actually verified 256/256. At N = 4096 the
spacing is 16, the radius is 7, the seed is
20261221, and a bootstrap costs ~88 s, so 8 live
control bootstraps alone would take ~12 min and
break the demo budget. This module therefore reuses
the N = 2048 machinery (tfhe_n2048, via
tfhe_lut8_full256's sweep/load helpers), exactly as
Round 158 did. The N = 4096 variant of these
circuits is left open, not silently substituted.

The live sweeps are NOT run by the demo: 320
corrected bootstraps at ~35 s each take about 3
hours, so they run as time-boxed stages outside the
demo, each stage writing its results to a stage
file, and the consolidated results are shipped in
tfhe_lut8_circuit_sbox_results.json and
tfhe_lut8_circuit_adder_results.json next to this
module. The demo runs a live control of 8 fixed
S-box inputs through the corrected bootstrap
(about 4-5 minutes), an exact plaintext
window-geometry check for all 256 S-box inputs,
and loads both shipped sweep files, asserting the
totals. The demo is deterministic: fixed seed
20261220, no unseeded randomness. The cyclic
garbage collector is disabled while bootstrapping,
as in Rounds 155-158.
"""

import gc
import json
import os
import random
import time

from platforms.signature_forensics.tfhe_n1024 import (
    _lwe_decode_phase)
from platforms.signature_forensics.round_157.tfhe_n2048 import (
    SEED, _bootstrap_corrected, _correct_keygen,
    _make_test_poly, _prep_bk_ntt,
    _rotation_error_corrected)
from platforms.signature_forensics.round_158.tfhe_lut8_full256 import (
    DIM, _encrypt_input, _window_of)

SPACING = 8
RADIUS = 3
IN_SCALE = 1 << 23
OUT_SCALE = 1 << 23
CONTROL_INPUTS = (0, 1, 127, 128, 254, 255, 42, 200)
SBOX_RESULTS_FILENAME = "tfhe_lut8_circuit_sbox_results.json"
ADDER_RESULTS_FILENAME = "tfhe_lut8_circuit_adder_results.json"

# The four fixed-seed random adder pairs, drawn with
# random.Random(20261220): (45, 48), (148, 198),
# (150, 115), (181, 7).
ADDER_PAIRS = (
    (0, 0),
    (255, 1),
    (255, 255),
    (127, 128),
    (45, 48),
    (148, 198),
    (150, 115),
    (181, 7),
)


def _gf_mul(a, b):
    """Multiply in GF(2^8) mod x^8 + x^4 + x^3 + x + 1."""
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        if a & 0x100:
            a ^= 0x11B
        b >>= 1
    return result


def _gf_inv(a):
    """Multiplicative inverse in GF(2^8); 0 maps to 0."""
    if a == 0:
        return 0
    for b in range(1, 256):
        if _gf_mul(a, b) == 1:
            return b
    raise ValueError("no inverse for %d" % a)


def _rotl8(value, n):
    return ((value << n) | (value >> (8 - n))) & 0xFF


def _build_aes_sbox():
    """AES S-box: GF(2^8) inversion followed by the
    standard affine transform (s = inv ^ rotl(inv,1)
    ^ rotl(inv,2) ^ rotl(inv,3) ^ rotl(inv,4) ^ 0x63).
    Checked at import against the known first row."""
    table = []
    for value in range(256):
        inv = _gf_inv(value)
        entry = (inv ^ _rotl8(inv, 1) ^ _rotl8(inv, 2)
                 ^ _rotl8(inv, 3) ^ _rotl8(inv, 4) ^ 0x63)
        table.append(entry & 0xFF)
    known_first_row = (0x63, 0x7C, 0x77, 0x7B, 0xF2, 0x6B,
                       0x6F, 0xC5, 0x30, 0x01, 0x67, 0x2B,
                       0xFE, 0xD7, 0xAB, 0x76)
    assert tuple(table[:16]) == known_first_row, (
        "AES S-box first row mismatch")
    assert sorted(table) == list(range(256)), (
        "AES S-box is not a permutation")
    return tuple(table)


AES_SBOX = _build_aes_sbox()


def _build_add3_table():
    """Full 256-entry table for one adder bit stage.
    Entry i depends only on its low 3 bits: a = i&1,
    b = (i>>1)&1, carry_in = (i>>2)&1. The packed
    output is sum_bit + 2*carry_out, in 0..3."""
    table = []
    for i in range(256):
        a = i & 1
        b = (i >> 1) & 1
        carry_in = (i >> 2) & 1
        sum_bit = a ^ b ^ carry_in
        carry_out = 1 if (a + b + carry_in) >= 2 else 0
        table.append(sum_bit + 2 * carry_out)
    return tuple(table)


ADD3 = _build_add3_table()


def _test_poly_sbox():
    return _make_test_poly(AES_SBOX, spacing=SPACING,
                           radius=RADIUS, out_scale=OUT_SCALE)


def _test_poly_add3():
    return _make_test_poly(ADD3, spacing=SPACING,
                           radius=RADIUS, out_scale=OUT_SCALE)


def _results_path(filename):
    """Path of a shipped consolidated sweep results
    file, next to this module."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        filename)


def sbox_trial(secret, ring_secret, bk_ntt, rng, test_poly,
               value):
    """One live corrected-bootstrap AES S-box trial.
    Returns (correct, got, seconds)."""
    ct = _encrypt_input(rng, secret, value)
    start = time.perf_counter()
    out = _bootstrap_corrected(secret, ring_secret, bk_ntt,
                               ct, test_poly)
    seconds = time.perf_counter() - start
    got = _lwe_decode_phase(secret, out, scale=OUT_SCALE)
    return got == AES_SBOX[value], got, seconds


def adder_pair(secret, ring_secret, bk_ntt, rng, test_poly,
               a, b):
    """One 8-bit adder evaluation: 8 bit stages, one
    LUT8 bootstrap each, carry propagating in
    plaintext between stages. Returns a dict with the
    decoded sum, the final carry, per-bit details, and
    the per-bit bootstrap seconds. The carry is
    plaintext between stages (see the module
    docstring); each stage's index is freshly
    encrypted from plaintext bits."""
    carry = 0
    got_sum = 0
    bits = {}
    seconds = []
    for i in range(8):
        a_bit = (a >> i) & 1
        b_bit = (b >> i) & 1
        index = a_bit + 2 * b_bit + 4 * carry
        ct = _encrypt_input(rng, secret, index)
        err = _rotation_error_corrected(secret, ct)
        landed = int(round(SPACING * index
                           + SPACING // 2 - err)) % 2048
        window = _window_of(landed)
        if window == index:
            mode = "ok"
        elif window is None:
            mode = "gap"
        else:
            mode = "neighbour"
        start = time.perf_counter()
        out = _bootstrap_corrected(secret, ring_secret,
                                   bk_ntt, ct, test_poly)
        secs = time.perf_counter() - start
        seconds.append(round(secs, 1))
        packed = _lwe_decode_phase(secret, out,
                                   scale=OUT_SCALE)
        sum_bit = packed & 1
        carry_out = (packed >> 1) & 1
        want_packed = ADD3[index]
        ok = packed == want_packed
        bits[str(i)] = {
            "a_bit": a_bit,
            "b_bit": b_bit,
            "carry_in": carry,
            "index": index,
            "packed_got": int(packed),
            "packed_want": int(want_packed),
            "sum_bit": int(sum_bit),
            "carry_out": int(carry_out),
            "correct": bool(ok),
            "seconds": round(secs, 1),
            "landed": int(landed),
            "mode": mode,
        }
        got_sum |= sum_bit << i
        carry = carry_out
    want_sum = (a + b) & 0xFF
    want_carry = (a + b) >> 8
    return {
        "a": a,
        "b": b,
        "got_sum": int(got_sum),
        "want_sum": int(want_sum),
        "got_carry": int(carry),
        "want_carry": int(want_carry),
        "correct": bool(got_sum == want_sum
                        and carry == want_carry),
        "bootstraps": 8,
        "seconds": seconds,
        "seconds_total": round(sum(seconds), 1),
        "bits": bits,
    }


def live_control():
    """Live control: the 8 fixed S-box inputs through
    the corrected bootstrap, on the shared Round 157
    key. Returns (correct, trials, per-input
    seconds)."""
    rng, secret, ring_secret, bk = _correct_keygen(
        SEED, dim=DIM)
    bk_ntt = _prep_bk_ntt(bk)
    test_poly = _test_poly_sbox()
    correct = 0
    seconds = []
    for value in CONTROL_INPUTS:
        ok, _, secs = sbox_trial(secret, ring_secret,
                                 bk_ntt, rng, test_poly,
                                 value)
        seconds.append(round(secs, 1))
        if ok:
            correct += 1
    return correct, len(CONTROL_INPUTS), seconds


def sbox_geometry_check():
    """Exact plaintext window-geometry check for all
    256 S-box inputs. The geometry depends only on
    the input, not on the table values, so this
    reproduces the Round 158 geometry result; it is
    cheap and exact, with no bootstrap involved.
    Returns (correct, trials, failures)."""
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


def load_shipped_sbox_results():
    """Load the consolidated S-box stage sweep shipped
    with this module. Returns the parsed JSON dict."""
    with open(_results_path(SBOX_RESULTS_FILENAME), "r",
              encoding="utf-8") as fh:
        return json.load(fh)


def load_shipped_adder_results():
    """Load the consolidated adder stage sweep shipped
    with this module. Returns the parsed JSON dict."""
    with open(_results_path(ADDER_RESULTS_FILENAME), "r",
              encoding="utf-8") as fh:
        return json.load(fh)


def tfhe_lut8_circuit_demo() -> dict:
    """Full 8-bit circuits from verified single-table
    LUT8s: live control of 8 S-box inputs, exact
    plaintext geometry for all 256 S-box inputs, and
    the shipped 256-input S-box live sweep plus the
    8-pair adder live sweep counts. Fast: it does NOT
    re-run the 320 staged bootstraps."""
    t0 = time.time()
    gc.disable()
    try:
        control_correct, control_trials, _ = live_control()
        geo_correct, geo_trials, geo_failures = (
            sbox_geometry_check())
        sbox = load_shipped_sbox_results()
        sbox_results = sbox["results"]
        sbox_correct = sum(1 for entry in sbox_results.values()
                           if entry["correct"])
        sbox_trials = len(sbox_results)
        sbox_failed = sorted(int(v) for v, entry
                             in sbox_results.items()
                             if not entry["correct"])
        sbox_failures = [{"input": int(v),
                          "got": sbox_results[v]["got"],
                          "want": AES_SBOX[int(v)],
                          "mode": sbox_results[v].get("mode")}
                         for v in sbox_failed]
        adder = load_shipped_adder_results()
        adder_results = adder["results"]
        adder_correct = sum(1 for entry in adder_results.values()
                            if entry["correct"])
        adder_trials = len(adder_results)
        adder_failed = sorted(adder_results.keys())
        adder_failed = [k for k in adder_failed
                        if not adder_results[k]["correct"]]
        adder_failures = [{"pair": k,
                           "got_sum": adder_results[k]["got_sum"],
                           "want_sum": adder_results[k]["want_sum"],
                           "got_carry": adder_results[k]["got_carry"],
                           "want_carry": adder_results[k]["want_carry"]}
                          for k in adder_failed]
        assert sbox_correct == 256 and sbox_trials == 256, (
            "S-box sweep incomplete: %d/%d"
            % (sbox_correct, sbox_trials))
        assert adder_correct == 8 and adder_trials == 8, (
            "adder sweep incomplete: %d/%d"
            % (adder_correct, adder_trials))
        assert control_correct == control_trials, (
            "live control failed: %d/%d"
            % (control_correct, control_trials))
        return {
            "lut8_circuit_sbox_correct": sbox_correct,
            "lut8_circuit_sbox_trials": sbox_trials,
            "lut8_circuit_sbox_feasible": sbox_correct == 256,
            "lut8_circuit_sbox_failed_inputs": sbox_failed,
            "lut8_circuit_sbox_failures": sbox_failures,
            "lut8_circuit_adder_correct": adder_correct,
            "lut8_circuit_adder_trials": adder_trials,
            "lut8_circuit_adder_feasible": adder_correct == 8,
            "lut8_circuit_adder_pairs": [
                list(pair) for pair in ADDER_PAIRS],
            "lut8_circuit_adder_failed_pairs": adder_failed,
            "lut8_circuit_adder_failures": adder_failures,
            "lut8_circuit_sbox_geometry_correct": geo_correct,
            "lut8_circuit_sbox_geometry_trials": geo_trials,
            "lut8_circuit_sbox_geometry_failures": geo_failures,
            "lut8_circuit_live_control_correct": control_correct,
            "lut8_circuit_live_control_trials": control_trials,
            "lut8_circuit_sbox_sweep_seconds_total": float(
                sbox["sweep_seconds_total"]),
            "lut8_circuit_sbox_sweep_stages": int(sbox["stages"]),
            "lut8_circuit_sbox_bootstraps": int(
                sbox["bootstraps"]),
            "lut8_circuit_adder_sweep_seconds_total": float(
                adder["sweep_seconds_total"]),
            "lut8_circuit_adder_sweep_stages": int(
                adder["stages"]),
            "lut8_circuit_adder_bootstraps": int(
                adder["bootstraps"]),
            "lut8_circuit_bootstraps_total": int(
                sbox["bootstraps"]) + int(adder["bootstraps"]),
            "lut8_circuit_seconds": round(time.time() - t0, 1),
        }
    finally:
        gc.enable()
