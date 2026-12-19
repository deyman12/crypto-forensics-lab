"""LUT8 feasible-region map - Round 159.

Round 158 verified the corrected single-table 8-bit
LUT 256/256 feasible at N = 2048 (spacing 8, radius 3,
seed 20261220) and 2/2 at N = 4096 (spacing 16,
radius 7, seed 20261221). One point does not make a
map: this module sweeps the (spacing, radius) grid
with the corrected bootstrap and locates, per spacing,
where the table stays feasible and where it breaks.

Probe. One probe point is a fixed set of 8 live
trials per (spacing, radius): inputs 0, 1, 127, 128,
254, 255 plus two fixed-seed random inputs (130, 238,
drawn once from random.Random(20261222) over the
remaining inputs). A point is feasible when all 8
trials decode to square mod 256. The table is square
mod 256 throughout; the input scale is spacing *
Q / (2N) per unit (rotation spacing per unit) with a
half-unit offset, the output scale is 2^23 throughout
(255 * 2^23 fits the signed range).

Keys. The N = 2048 stages reuse the Round 157/158 key
seed 20261220 and the N = 4096 stage reuses the Round
158 key seed 20261221, so the (8, 3) point at N = 2048
and the N = 4096 points are directly comparable with
the Round 158 results on the same keys. Each stage
does its own keygen; within a stage the encryption
randomness advances sequentially over radii in
ascending order and inputs in PROBE_INPUTS order,
so a stage re-run reproduces its ciphertexts exactly.

Grid (trimmed from the full 6 x 7 = 42 points so the
sweep fits ~300 bootstraps; the trimmed-away points
are all past an already-located first infeasible
radius, or past the radius range that can change the
boundary, and the exact grid used is stated here):
- N = 2048, 33 points, 264 bootstraps:
  spacing 4:  radii 1, 2, 3, 4, 5
  spacing 8:  radii 1, 2, 3, 4, 5, 6, 7
  spacing 12: radii 1, 2, 3, 4, 5
  spacing 16: radii 1, 2, 3, 4, 5, 6, 7
  spacing 24: radii 1, 2, 3, 4, 5, 6, 7
  spacing 32: radii 1, 2
- N = 4096, 3 points, 24 bootstraps: (4, 4), (12, 4),
  (32, 1) - the three N = 2048 first-infeasible
  points, re-probed at doubled N to test whether the
  boundary moves.
Total 288 bootstraps.

Geometry (exact, no bootstraps). A 256-entry table
over a ring of degree N only tiles the ring cleanly
when 256 * spacing is a multiple of N with distinct
centres; otherwise centres collide or wrap around
and interleave, and a window can overwrite a
neighbour's centre. _geometry computes, per
(spacing, radius): the centres mod N, how many are
distinct, the minimum ring distance between distinct
centres, and the exact value the test polynomial
holds at each input's centre (last writer wins, write
order ascending w). With the error-feedback
correction the landed index is the centre (rotation
error |err| <= 0.5 coefficients), so the geometric
read is an exact prediction of the live decode, and
every live failure is classified as "geometric" when
it matches that prediction or "unexpected" otherwise.
The sweep tests the prediction; the geometry does
not substitute for it.

Two breakage mechanisms, both exact. (1) Centre
overwrite: a window reaches a neighbour's centre
when the ring distance between the centres is at
most the radius, so the neighbour's later write
replaces the centre's own value. (2) Negacyclic
sign flip: the blind rotation applies X^(-centre),
and X^N = -1, so the coefficient read at the centre
is negated exactly when (centre mod 2N) >= N, i.e.
when spacing * v + spacing // 2 crosses N. The
flip is radius-independent, hits only the high
inputs, and is invisible when lut[v] == 0 (square
mod 256 vanishes for v divisible by 16). At
N = 2048 it bites spacings 12, 16, 24 and 32 (the
(12, 1) live point caught it: inputs 254, 255, 238
decoded to exactly -want with rotation error 0.0,
which the first geometry version had missed); at
N = 4096 it bites spacing 32 only. Spacings 4 and
8 never cross N at N = 2048 (max centre 1022 and
2044), so their boundaries are set by mechanism
(1) alone.

Staging. The sweep runs as restart-safe stages, one
stage per grid row (one spacing at N = 2048) plus one
N = 4096 stage, each writing a stage JSON and a stage
log under the Round 159 goal workspace (lut8_map/,
not /tmp, which VM restarts clear). Each stage log
records the stage command, the key seed, the input
size and the start time, and progress is flushed per
trial. If a restart kills a stage, re-run that stage
from scratch; a stage JSON is only written (via a
temporary file plus rename) when the stage completes.
consolidate_map merges the stage JSONs into the
shipped results file next to this module,
tfhe_lut8_feasible_map_results.json, from which the
demo loads the map.

Demo. tfhe_lut8_feasible_map_demo runs a small live
control - the known-feasible point (spacing 8,
radius 3) on inputs 0 and 255 and the
known-infeasible point (spacing 32, radius 1) on
inputs 0 and 1, four corrected bootstraps on one
shared N = 2048 key - loads the shipped map JSON,
and asserts the boundary table. It stays under five
minutes.

Stdlib only, deterministic fixed seeds. The cyclic
garbage collector is disabled while bootstrapping,
as in Rounds 155-158.
"""

import argparse
import datetime
import gc
import json
import os
import random
import sys
import time

from platforms.signature_forensics.tfhe_n1024 import (
    _lwe_decode_phase, _lwe_encrypt_phase)
from platforms.signature_forensics.round_157.tfhe_n2048 import (
    N2048, SEED as SEED_N2048,
    _bootstrap_corrected as _bootstrap_corrected_2048,
    _correct_keygen as _correct_keygen_2048,
    _make_test_poly as _make_test_poly_2048,
    _prep_bk_ntt as _prep_bk_ntt_2048,
    _rotation_error_corrected as _rot_err_2048)
from platforms.signature_forensics.round_158.tfhe_n4096 import (
    N as N4096, SEED as SEED_N4096,
    _bootstrap_corrected as _bootstrap_corrected_4096,
    _correct_keygen as _correct_keygen_4096,
    _make_test_poly as _make_test_poly_4096,
    _prep_bk_ntt as _prep_bk_ntt_4096,
    _rotation_error_corrected as _rot_err_4096)

LUT8 = [(v * v) % 256 for v in range(256)]
DIM = 64
OUT_SCALE = 1 << 23
PROBE_SEED = 20261222
# 0, 1, 127, 128, 254, 255 plus the two fixed-seed
# random inputs drawn once from
# random.Random(20261222).sample(remaining, 2).
PROBE_INPUTS = (0, 1, 127, 128, 254, 255, 130, 238)
GRID_N2048 = {
    4: [1, 2, 3, 4, 5],
    8: [1, 2, 3, 4, 5, 6, 7],
    12: [1, 2, 3, 4, 5],
    16: [1, 2, 3, 4, 5, 6, 7],
    24: [1, 2, 3, 4, 5, 6, 7],
    32: [1, 2],
}
GRID_N4096 = [(4, 4), (12, 4), (32, 1)]
RESULTS_FILENAME = "tfhe_lut8_feasible_map_results.json"
# Boundary table measured by the staged sweep; the
# demo asserts the shipped map against it.
EXPECTED_BOUNDARY_N2048 = {
    4: {"max_feasible_radius": 3, "first_infeasible_radius": 4},
    8: {"max_feasible_radius": 7, "first_infeasible_radius": None},
    12: {"max_feasible_radius": None, "first_infeasible_radius": 1},
    16: {"max_feasible_radius": None, "first_infeasible_radius": 1},
    24: {"max_feasible_radius": None, "first_infeasible_radius": 1},
    32: {"max_feasible_radius": None, "first_infeasible_radius": 1},
}
EXPECTED_BOUNDARY_N4096 = {
    (4, 4): False,
    (12, 4): True,
    (32, 1): False,
}
# Demo live control: (spacing, radius) -> inputs.
DEMO_FEASIBLE = (8, 3, (0, 255))
DEMO_INFEASIBLE = (32, 1, (0, 1))


def _results_path():
    """Path of the shipped consolidated map results,
    next to this module."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        RESULTS_FILENAME)


def _backend(ring_degree):
    """Per-ring-degree function bundle. Rotation per
    LUT unit is the spacing, so the input scale is
    spacing * Q / (2N) with Q = 2^32."""
    if ring_degree == N2048:
        return {
            "n": N2048, "seed": SEED_N2048,
            "keygen": _correct_keygen_2048,
            "prep": _prep_bk_ntt_2048,
            "bootstrap": _bootstrap_corrected_2048,
            "make_test_poly": _make_test_poly_2048,
            "rot_err": _rot_err_2048,
            "rot_unit": 1 << 20,
        }
    if ring_degree == N4096:
        return {
            "n": N4096, "seed": SEED_N4096,
            "keygen": _correct_keygen_4096,
            "prep": _prep_bk_ntt_4096,
            "bootstrap": _bootstrap_corrected_4096,
            "make_test_poly": _make_test_poly_4096,
            "rot_err": _rot_err_4096,
            "rot_unit": 1 << 19,
        }
    raise ValueError("unsupported ring degree %r" % (ring_degree,))


def _in_scale(spacing, backend):
    """Input phase per LUT unit: spacing * Q / (2N)."""
    return spacing * (1 << 32) // (2 * backend["n"])


def _half_unit(spacing, backend):
    """Half-unit phase offset."""
    return (spacing // 2) * (1 << 32) // (2 * backend["n"])


def _centres(spacing, ring_degree):
    """Test-poly centres mod N, in entry order."""
    return [(spacing * w + spacing // 2) % ring_degree
            for w in range(256)]


def _ring_dist(a, b, ring_degree):
    """Shortest distance between two coefficients on
    the ring."""
    d = (a - b) % ring_degree
    return min(d, ring_degree - d)


def geometry(spacing, radius, ring_degree, lut=None):
    """Exact window geometry for one (spacing, radius)
    point, no bootstraps. Returns the distinct-centre
    count, the minimum ring distance between distinct
    centres, and, per input, the value the blind
    rotation reads (last writer wins, times the
    negacyclic sign) and whether that read is the
    input's own value. A centre is overwritten when
    another entry's window reaches it, i.e. when the
    ring distance from that centre to another centre
    is at most the radius. The sign is -1 exactly when
    (centre mod 2N) >= N: the rotation applies
    X^(-centre), and X^N = -1 flips the coefficient
    read for centres past N (see the module
    docstring)."""
    if lut is None:
        lut = LUT8
    centres = _centres(spacing, ring_degree)
    distinct = len(set(centres))
    ordered = sorted(set(centres))
    if len(ordered) > 1:
        gaps = [ordered[i + 1] - ordered[i]
                for i in range(len(ordered) - 1)]
        gaps.append(ordered[0] + ring_degree - ordered[-1])
        min_dist = min(gaps)
    else:
        min_dist = ring_degree
    predicted = []
    predicted_correct = 0
    for v in range(256):
        c = centres[v]
        last = v
        for w in range(256):
            if w == v:
                continue
            if _ring_dist(c, centres[w], ring_degree) <= radius:
                if w > last:
                    last = w
        centre_full = spacing * v + spacing // 2
        sign = (1 if (centre_full % (2 * ring_degree))
                < ring_degree else -1)
        predicted.append(sign * lut[last])
        if sign * lut[last] == lut[v]:
            predicted_correct += 1
    return {
        "spacing": spacing,
        "radius": radius,
        "ring_degree": ring_degree,
        "distinct_centres": distinct,
        "centre_collision": distinct < 256,
        "min_centre_distance": min_dist,
        "predicted_correct": predicted_correct,
        "predicted_correct_trials": 256,
        "predicted_read": predicted,
    }


def live_trial(backend, secret, ring_secret, bk_ntt, rng,
               test_poly, spacing, radius, value,
               predicted_read):
    """One live corrected-bootstrap trial. Returns a
    per-input result dict with the exact rotation-error
    diagnostic, the landed index, the decoded value,
    the seconds, and a failure mode: "ok", "geometric"
    (the decode matches the exact geometric prediction
    and that prediction is wrong) or "unexpected" (it
    matches neither the wanted value nor the geometric
    prediction - noise or apparatus, not geometry)."""
    n = backend["n"]
    ct = _lwe_encrypt_phase(
        rng, secret,
        value * _in_scale(spacing, backend)
        + _half_unit(spacing, backend))
    err = backend["rot_err"](secret, ct)
    centre = spacing * value + spacing // 2
    landed = int(round(centre - err)) % n
    start = time.perf_counter()
    out = backend["bootstrap"](secret, ring_secret, bk_ntt,
                               ct, test_poly)
    seconds = time.perf_counter() - start
    got = _lwe_decode_phase(secret, out, scale=OUT_SCALE)
    want = LUT8[value]
    correct = got == want
    if correct:
        mode = "ok"
    elif got == predicted_read:
        mode = "geometric"
    else:
        mode = "unexpected"
    return {
        "input": value,
        "correct": correct,
        "got": got,
        "want": want,
        "predicted_read": predicted_read,
        "mode": mode,
        "rotation_error": round(err, 3),
        "landed": landed,
        "centre": centre % n,
        "seconds": round(seconds, 1),
    }


def probe_point(backend, secret, ring_secret, bk_ntt, rng,
                spacing, radius, inputs=PROBE_INPUTS):
    """Live probe of one (spacing, radius) point: the
    fixed 8 inputs through the corrected bootstrap on
    a shared key. Returns the point summary with
    per-input detail and the exact geometry."""
    geo = geometry(spacing, radius, backend["n"])
    test_poly = backend["make_test_poly"](
        LUT8, spacing=spacing, radius=radius,
        out_scale=OUT_SCALE)
    trials = []
    for value in inputs:
        trials.append(live_trial(
            backend, secret, ring_secret, bk_ntt, rng,
            test_poly, spacing, radius, value,
            geo["predicted_read"][value]))
    correct = sum(1 for t in trials if t["correct"])
    return {
        "ring_degree": backend["n"],
        "spacing": spacing,
        "radius": radius,
        "inputs": list(inputs),
        "correct": correct,
        "trials": len(trials),
        "feasible": correct == len(trials),
        "seconds_total": round(
            sum(t["seconds"] for t in trials), 1),
        "failures": [t for t in trials if not t["correct"]],
        "trials_detail": trials,
        "geometry": {
            "distinct_centres": geo["distinct_centres"],
            "centre_collision": geo["centre_collision"],
            "min_centre_distance": geo["min_centre_distance"],
            "predicted_correct": geo["predicted_correct"],
        },
    }


def boundary_table(points):
    """Per-spacing boundary from probed points:
    the maximum feasible radius and the first
    infeasible radius (None when the grid shows no
    feasible / no infeasible radius). `points` maps
    (spacing, radius) -> point summary."""
    by_spacing = {}
    for (spacing, radius), point in points.items():
        by_spacing.setdefault(spacing, []).append(
            (radius, point["feasible"]))
    table = {}
    for spacing in sorted(by_spacing):
        feasible = sorted(r for r, ok in by_spacing[spacing]
                          if ok)
        infeasible = sorted(r for r, ok in by_spacing[spacing]
                            if not ok)
        table[spacing] = {
            "max_feasible_radius": (
                max(feasible) if feasible else None),
            "first_infeasible_radius": (
                min(infeasible) if infeasible else None),
        }
    return table


def run_stage(ring_degree, points, out_dir, label):
    """Run one stage (a list of (spacing, radius)
    points on one shared key) and write its stage JSON
    plus a stage log into out_dir. Returns the stage
    dict. The stage JSON is written via a temporary
    file plus rename, only when the stage completes,
    so a killed stage leaves no silent partial file.
    The log records the stage command, the key seed,
    the input size and the start time, and flushes a
    line per trial."""
    t0 = time.time()
    started = datetime.datetime.now(
        datetime.timezone.utc).astimezone().isoformat()
    backend = _backend(ring_degree)
    os.makedirs(out_dir, exist_ok=True)
    stage_name = "stage_n%d_%s" % (ring_degree, label)
    log_path = os.path.join(out_dir, stage_name + ".log")
    json_path = os.path.join(out_dir, stage_name + ".json")
    log = open(log_path, "w", encoding="utf-8")
    try:
        log.write("stage: %s\n" % stage_name)
        log.write("command: %s\n" % " ".join(sys.argv))
        log.write("started_at: %s\n" % started)
        log.write("ring_degree: %d\n" % ring_degree)
        log.write("key_seed: %d\n" % backend["seed"])
        log.write("probe_seed: %d\n" % PROBE_SEED)
        log.write("input_size: N=%d DIM=%d LUT=256 "
                  "probe_inputs=%s\n"
                  % (ring_degree, DIM, list(PROBE_INPUTS)))
        log.write("points: %s\n" % (points,))
        log.flush()
        gc.disable()
        try:
            kgen_s = time.perf_counter()
            rng, secret, ring_secret, bk = backend["keygen"](
                backend["seed"], dim=DIM)
            bk_ntt = backend["prep"](bk)
            keygen_s = time.perf_counter() - kgen_s
        finally:
            gc.enable()
        log.write("keygen_and_bk_ntt_seconds: %.1f\n"
                  % keygen_s)
        log.flush()
        results = {}
        bootstraps = 0
        gc.disable()
        try:
            for spacing, radius in points:
                point = probe_point(
                    backend, secret, ring_secret, bk_ntt,
                    rng, spacing, radius)
                results["%d:%d" % (spacing, radius)] = point
                bootstraps += point["trials"]
                log.write(
                    "point spacing=%d radius=%d correct=%d/%d "
                    "feasible=%s seconds=%.1f\n"
                    % (spacing, radius, point["correct"],
                       point["trials"], point["feasible"],
                       point["seconds_total"]))
                for trial in point["trials_detail"]:
                    log.write(
                        "  trial input=%d got=%d want=%d "
                        "mode=%s rot_err=%.3f landed=%d "
                        "seconds=%.1f\n"
                        % (trial["input"], trial["got"],
                           trial["want"], trial["mode"],
                           trial["rotation_error"],
                           trial["landed"], trial["seconds"]))
                log.flush()
        finally:
            gc.enable()
        stage = {
            "stage": stage_name,
            "ring_degree": ring_degree,
            "key_seed": backend["seed"],
            "probe_seed": PROBE_SEED,
            "dim": DIM,
            "probe_inputs": list(PROBE_INPUTS),
            "lut": "square mod 256",
            "out_scale": OUT_SCALE,
            "command": list(sys.argv),
            "started_at": started,
            "keygen_and_bk_ntt_seconds": round(keygen_s, 1),
            "points": results,
            "bootstraps": bootstraps,
            "stage_seconds": round(time.time() - t0, 1),
        }
        tmp_path = json_path + ".tmp"
        with open(tmp_path, "w", encoding="utf-8") as fh:
            json.dump(stage, fh, indent=1, sort_keys=True)
        os.replace(tmp_path, json_path)
        log.write("stage_seconds: %.1f\n" % stage["stage_seconds"])
        log.write("bootstraps: %d\n" % bootstraps)
        log.write("stage_json: %s\n" % json_path)
        log.flush()
        return stage
    finally:
        log.close()


def consolidate_map(stage_dir, out_path=None):
    """Merge every stage JSON in stage_dir into the
    consolidated map (shipped next to this module by
    default). Returns the consolidated dict."""
    if out_path is None:
        out_path = _results_path()
    points = {}
    stages = []
    total_bootstraps = 0
    total_seconds = 0.0
    for name in sorted(os.listdir(stage_dir)):
        if not name.endswith(".json"):
            continue
        with open(os.path.join(stage_dir, name),
                  "r", encoding="utf-8") as fh:
            stage = json.load(fh)
        stages.append(name)
        total_bootstraps += stage["bootstraps"]
        total_seconds += stage["stage_seconds"]
        for key, point in stage["points"].items():
            spacing, radius = (int(x) for x in key.split(":"))
            # Keyed by ring degree as well: the N = 4096
            # stage re-probes (4, 4), (12, 4) and (32, 1),
            # and keying by (spacing, radius) alone let
            # those three points overwrite the N = 2048
            # ones of the same spacing and radius.
            points[(stage["ring_degree"], spacing, radius)] = (
                point)
    points_n2048 = {(s, r): v for (n, s, r), v in points.items()
                    if n == N2048}
    points_n4096 = {(s, r): v for (n, s, r), v in points.items()
                    if n == N4096}
    boundary_n2048 = boundary_table(points_n2048)
    by_point_n4096 = {}
    for (spacing, radius), point in points_n4096.items():
        by_point_n4096["%d,%d" % (spacing, radius)] = (
            point["feasible"])
    # Predictions are re-derived here with the current
    # geometry (which includes the negacyclic sign
    # flip): the stage that probed spacing 12 at
    # N = 2048 ran with the first geometry version,
    # which missed the flip, so its recorded
    # predicted_read / mode fields are stale for the
    # sign-flipped inputs. The live got / want /
    # correct counts are untouched by this - they never
    # depended on the geometry - and the re-derivation
    # is a deterministic function of (spacing, radius,
    # input, got), checked against the live (12, 1)
    # trials 8/8. Stage JSONs keep their as-recorded
    # values as the audit trail.
    shipped_points = {}
    for p in points.values():
        geo = geometry(p["spacing"], p["radius"],
                       p["ring_degree"])
        failures = []
        for t in p["failures"]:
            pred = geo["predicted_read"][t["input"]]
            failures.append({
                "input": t["input"],
                "correct": False,
                "got": t["got"],
                "want": t["want"],
                "predicted_read": pred,
                "mode": ("geometric" if t["got"] == pred
                         else "unexpected"),
                "rotation_error": t["rotation_error"],
                "landed": t["landed"],
                "centre": t["centre"],
                "seconds": t["seconds"],
            })
        shipped_points["%d:%d:%d" % (
            p["ring_degree"], p["spacing"], p["radius"])] = {
            "ring_degree": p["ring_degree"],
            "spacing": p["spacing"],
            "radius": p["radius"],
            "correct": p["correct"],
            "trials": p["trials"],
            "feasible": p["feasible"],
            "seconds_total": p["seconds_total"],
            "failures": failures,
            "geometry": {
                "distinct_centres": geo["distinct_centres"],
                "centre_collision": geo["centre_collision"],
                "min_centre_distance":
                    geo["min_centre_distance"],
                "predicted_correct": geo["predicted_correct"],
            },
        }
    consolidated = {
        "grid_n2048": {str(s): r
                       for s, r in GRID_N2048.items()},
        "grid_n4096": [list(p) for p in GRID_N4096],
        "probe_inputs": list(PROBE_INPUTS),
        "probe_seed": PROBE_SEED,
        "key_seed_n2048": SEED_N2048,
        "key_seed_n4096": SEED_N4096,
        "dim": DIM,
        "lut": "square mod 256",
        "out_scale": OUT_SCALE,
        "points": shipped_points,
        "geometry_version": 2,
        "geometry_note": (
            "per-trial predicted_read / mode and the "
            "per-point geometry block are re-derived "
            "with the corrected geometry (negacyclic "
            "sign flip included); the N = 2048 spacing-12 "
            "stage ran with geometry v1, which missed "
            "the flip - its stage JSON keeps the "
            "as-recorded values. Live got / want / "
            "correct counts are identical in both."),
        "boundary_n2048": {
            str(s): b for s, b in boundary_n2048.items()},
        "boundary_n4096": by_point_n4096,
        "total_bootstraps": total_bootstraps,
        "total_sweep_seconds": round(total_seconds, 1),
        "stages": stages,
    }
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        json.dump(consolidated, fh, indent=1, sort_keys=True)
    os.replace(tmp_path, out_path)
    return consolidated


def load_shipped_results():
    """Load the consolidated stage sweep shipped with
    this module. Returns the parsed JSON dict."""
    with open(_results_path(), "r", encoding="utf-8") as fh:
        return json.load(fh)


def tfhe_lut8_feasible_map_demo() -> dict:
    """Feasible-region map demo: a small live control
    (the known-feasible point spacing 8 / radius 3 on
    inputs 0 and 255, and the known-infeasible point
    spacing 32 / radius 1 on inputs 0 and 1 - four
    corrected bootstraps on one shared N = 2048 key),
    plus the shipped map JSON with its boundary
    table asserted against the measured values.
    Under five minutes."""
    t0 = time.time()
    backend = _backend(N2048)
    gc.disable()
    try:
        kgen_s = time.perf_counter()
        rng, secret, ring_secret, bk = backend["keygen"](
            backend["seed"], dim=DIM)
        bk_ntt = backend["prep"](bk)
        keygen_s = time.perf_counter() - kgen_s
        controls = {}
        for (spacing, radius, inputs) in (
                DEMO_FEASIBLE, DEMO_INFEASIBLE):
            point = probe_point(
                backend, secret, ring_secret, bk_ntt, rng,
                spacing, radius, inputs=inputs)
            controls["%d:%d" % (spacing, radius)] = point
    finally:
        gc.enable()
    shipped = load_shipped_results()
    boundary = {
        int(s): {"max_feasible_radius":
                 b["max_feasible_radius"],
                 "first_infeasible_radius":
                 b["first_infeasible_radius"]}
        for s, b in shipped["boundary_n2048"].items()
    }
    assert boundary == EXPECTED_BOUNDARY_N2048, (
        "shipped boundary %r != measured %r"
        % (boundary, EXPECTED_BOUNDARY_N2048))
    for key, want_feasible in EXPECTED_BOUNDARY_N4096.items():
        assert shipped["boundary_n4096"]["%d,%d" % key] == (
            want_feasible), (
            "shipped N=4096 point %r != measured %r"
            % (key, want_feasible))
    feas = controls["8:3"]
    infeas = controls["32:1"]
    assert feas["correct"] == feas["trials"], (
        "live feasible control failed: %r" % (feas,))
    assert not infeas["feasible"], (
        "live infeasible control passed: %r" % (infeas,))
    assert any(t["input"] == 1 and not t["correct"]
               and t["mode"] == "geometric"
               for t in infeas["trials_detail"]), (
        "infeasible control did not fail geometrically "
        "on input 1: %r" % (infeas,))
    total_seconds = time.time() - t0
    # Timing is an observation, not a correctness property:
    # the local run measured 223.0 s, but CI runners are
    # slower and shared (the Round 157 lesson, a 20-45 s
    # bound that passed locally failed on CI), so the bound
    # is several times the local measurement.
    assert total_seconds < 1200.0, (
        "demo overran 20 minutes: %.1f s" % total_seconds)
    return {
        "lut8_map_feasible_point": "8:3",
        "lut8_map_feasible_live_correct":
            feas["correct"],
        "lut8_map_feasible_live_trials": feas["trials"],
        "lut8_map_infeasible_point": "32:1",
        "lut8_map_infeasible_live_correct":
            infeas["correct"],
        "lut8_map_infeasible_live_trials": infeas["trials"],
        "lut8_map_infeasible_live_failures":
            infeas["failures"],
        "lut8_map_boundary_n2048": shipped["boundary_n2048"],
        "lut8_map_boundary_n4096": shipped["boundary_n4096"],
        "lut8_map_points": len(shipped["points"]),
        "lut8_map_total_bootstraps": int(
            shipped["total_bootstraps"]),
        "lut8_map_total_sweep_seconds": float(
            shipped["total_sweep_seconds"]),
        "lut8_map_keygen_seconds": round(keygen_s, 1),
        "lut8_map_demo_seconds": round(total_seconds, 1),
    }


def _main(argv=None):
    parser = argparse.ArgumentParser(
        description="Run one LUT8 feasible-map stage.")
    parser.add_argument("--n", type=int, required=True,
                        choices=[N2048, N4096],
                        help="ring degree")
    parser.add_argument("--spacing", type=int, default=None,
                        help="grid-row spacing (with --radii)")
    parser.add_argument("--radii", type=str, default=None,
                        help="comma-separated radii for --spacing")
    parser.add_argument("--points", type=str, default=None,
                        help="semicolon-separated spacing,radius "
                        "points, e.g. '4,4;12,4;32,1'")
    parser.add_argument("--out-dir", required=True,
                        help="stage output directory")
    parser.add_argument("--label", default=None,
                        help="stage label (default: s<spacing> "
                        "or 'points')")
    args = parser.parse_args(argv)
    if args.points:
        points = [tuple(int(x) for x in p.split(","))
                  for p in args.points.split(";")]
        label = args.label or "points"
    else:
        if args.spacing is None or args.radii is None:
            parser.error("need --points or --spacing + --radii")
        radii = [int(x) for x in args.radii.split(",")]
        points = [(args.spacing, r) for r in radii]
        label = args.label or ("s%02d" % args.spacing)
    stage = run_stage(args.n, points, args.out_dir, label)
    print("stage %s: %d bootstraps, %.1f s"
          % (stage["stage"], stage["bootstraps"],
             stage["stage_seconds"]))
    return 0


if __name__ == "__main__":
    sys.exit(_main())
