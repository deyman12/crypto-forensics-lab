"""Randstorm pipeline-mismatch false negatives (Round 194).

Question: a scanner that replays only creation timestamps recovers
keys whose seed was a timestamp. What does it recover when the
generation pipeline did not use a timestamp seed at all, or when its
replay window is centered on the wrong time? This module measures
that mismatch on synthetic keys only, using the same generator and
the same key derivation as Experiment 03 and as the companion
pure-model module of this round, so the measured gap is a pipeline
mismatch, not an implementation difference.

Shared construction (identical in Experiment 03, in the companion
pure-model module, and here):

- MWC1616: s0 starts as seed32, s1 starts as seed32 XOR
  0x9E3779B9, multipliers 18273 and 36909, one 32-bit output is
  ((s0 and 0xFFFF) left-shifted 16) OR (s1 and 0xFFFF).
- Key derivation: 32 bytes drawn from the generator stream, taken
  as a big-endian integer modulo (N minus 1), plus 1, where N is the
  secp256k1 group order. The address is the compressed P2PKH
  address of that key.

Verified facts, with sources:

- Unciphered published Randstorm on 14 November 2023 after about
  22 months of coordinated disclosure.
- The root is the SecureRandom() function in the JSBN library used
  by BitcoinJS until March 2014, which filled its entropy pool
  from the era browsers' Math.random().
- The MWC1616 label is verified: Math.random() in the era V8
  Chrome engine was implemented as MWC1616, a multiply-with-carry
  generator with an effective state of about 32 bits.
- Unciphered wrote that an attacker usually needs something
  generated from Math.random() at wallet creation time, usually
  the wallet GUID or IV, and that reduces the work to about 32
  to 64 bits.
- Only 3 to 5 percent of potentially affected wallets were
  practically attackable.

Qualification, stated plainly: the "one candidate per millisecond"
model is a simplification. The real pipeline is MWC1616 state,
then pool filling, then RC4 stirring, then key derivation.
Candidates per millisecond depend on how many times Math.random()
was called and how the pool was filled, and that varies by
browser, version, and site. This module models the simplified
pipelines (timestamp seed, raw 32-bit seed) and measures what a
scanner loses when it assumes one pipeline while the keys came
from another. It does not model the pool filling or RC4 stages.

Pipelines measured here:

- Pipeline A (timestamp-seeded): the key comes from MWC1616
  seeded with a creation timestamp, exactly as Experiment 03
  wallet_key_at.
- Pipeline B (raw-seed): the key comes from MWC1616 seeded with
  a raw 32-bit seed value that is not a timestamp. The raw seeds
  used here are arbitrary 32-bit values in a reduced window,
  standing in for GUID or IV derived seeds.
- Pipeline A-offset: the key comes from MWC1616 seeded with a
  timestamp, but the attack window is centered on the wrong time
  (offset by 1,000,000 seconds), to measure how window
  mis-centering degrades recovery.

Deliberate window reductions (the staged run must finish in
minutes, not days):

- Real pure-seed space: 2 to the power 32, about 4.29 billion
  seeds. Reduced raw-seed window in the staged run: 5,000 values.
- Real timestamp-millisecond space over 2011 to 2015:
  157,766,399 seconds, about 1.58 times 10 to the power 11
  millisecond candidates. Reduced timestamp window in the staged
  run: 5,000 seconds.
- The demo live proof uses still smaller windows (200 candidates)
  and 10 keys per set, and runs in seconds.

Scope: synthetic keys only, generated in this module from the
seed below. No mainnet addresses, no real target lists, no live
balance checks, no real wallet data of any kind. The negative
control (full-entropy keys from os.urandom, never passed through
MWC1616) must recover 0 of 50, proving the recovery comes from
the weak generator, not from the address-matching machinery.

The chain-advance check does not apply to this module: there is
no chained bootstrap here, so none is claimed.

No computed float is ever compared with exact equality in this
module: every float comparison against a reference uses an
absolute tolerance of 1e-9.
"""

import json
import os
import random
import sys
import time

from pathlib import Path

# Running the file directly (python3 <module>.py) needs
# the repo root on sys.path for the platform imports
# below. Four levels up from this file (round_194 ->
# signature_forensics -> platforms -> repo root) under
# the new per-round layout; three levels up resolves
# to platforms/, not the repo root.
_REPO_ROOT = os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

sys.path.insert(0, str(Path(_REPO_ROOT) / "tools"))
from secp256k1_lab import N, p2pkh_address  # noqa: E402

# Seed set EXPLICITLY here. Never import SEED from a
# shared module: the demo reports the seed the staged
# numbers were actually computed on.
SEED = 1942211

# Tolerance for every float comparison against a
# reference in this module. Load-bearing: computed
# floats must never be compared with exact equality.
FLOAT_TOLERANCE = 1e-9

# Generation and attack windows (deliberately reduced,
# see the docstring). The timestamp base is 2012-01-01
# 00:00:00 UTC, the same base Experiment 03 uses.
BASE_TIMESTAMP = 1325376000
WINDOW_SECONDS = 5000
RAW_SEED_BASE = 700000
RAW_WINDOW = 5000
OFFSET_SECONDS = 1000000
KEYS_PER_SET = 50

# Live-proof sizes for the demo (small, runs in seconds).
DEMO_WINDOW = 200
DEMO_KEYS_PER_SET = 10

# Real spaces, stated for scale, never enumerated.
REAL_PURE_SEED_SPACE = 2 ** 32
REAL_TIMESTAMP_MILLISECOND_SPACE = 157766399000

STAGED_PATH = (Path(__file__).resolve().parent
               / "randstorm_pipeline_mismatch_staged.json")


class MWC1616:
    """Multiply-with-carry generator with two 16-bit-ish states.

    Total internal state seeded here: 32 bits. That is the point.
    Identical construction to Experiment 03.
    """

    def __init__(self, seed32):
        self.s0 = seed32 & 0xFFFFFFFF
        self.s1 = (seed32 ^ 0x9E3779B9) & 0xFFFFFFFF
        if self.s0 == 0:
            self.s0 = 1
        if self.s1 == 0:
            self.s1 = 1

    def next_u32(self):
        self.s0 = (18273 * (self.s0 & 0xFFFF) + (self.s0 >> 16)) & 0xFFFFFFFF
        self.s1 = (36909 * (self.s1 & 0xFFFF) + (self.s1 >> 16)) & 0xFFFFFFFF
        return ((self.s0 & 0xFFFF) << 16) | (self.s1 & 0xFFFF)

    def key_bytes(self, nbytes=32):
        out = bytearray()
        while len(out) < nbytes:
            out += self.next_u32().to_bytes(4, "big")
        return bytes(out[:nbytes])


def key_from_seed(seed32):
    """Key from MWC1616 seeded with a raw 32-bit seed value."""
    gen = MWC1616(seed32)
    return int.from_bytes(gen.key_bytes(), "big") % (N - 1) + 1


def wallet_key_at(timestamp):
    """The lab wallet: seed equals creation timestamp.

    Identical to Experiment 03 wallet_key_at.
    """
    return key_from_seed(timestamp)


def generate_key_sets(n_keys, window, seed):
    """Generate the three synthetic key sets plus the control.

    Returns a dict of generation pipeline name to a record with
    the seed values used and the P2PKH addresses derived from
    them. All draws use seeded RNGs, so the sets are
    reproducible from the module seed. The control keys come
    from os.urandom full entropy and never pass through
    MWC1616.
    """
    rng = random.Random(seed)
    ts_seeds = sorted(rng.sample(
        range(BASE_TIMESTAMP, BASE_TIMESTAMP + window), n_keys))
    raw_seeds = sorted(rng.sample(
        range(RAW_SEED_BASE, RAW_SEED_BASE + window), n_keys))
    offset_seeds = sorted(rng.sample(
        range(BASE_TIMESTAMP + OFFSET_SECONDS,
              BASE_TIMESTAMP + OFFSET_SECONDS + window), n_keys))
    sets = {
        "pipeline_a_timestamp": {
            "seed_values": ts_seeds,
            "addresses": [p2pkh_address(wallet_key_at(ts))
                          for ts in ts_seeds],
        },
        "pipeline_b_raw_seed": {
            "seed_values": raw_seeds,
            "addresses": [p2pkh_address(key_from_seed(s))
                          for s in raw_seeds],
        },
        "pipeline_a_offset": {
            "seed_values": offset_seeds,
            "addresses": [p2pkh_address(wallet_key_at(ts))
                          for ts in offset_seeds],
        },
    }
    control_keys = []
    for _ in range(n_keys):
        key = int.from_bytes(os.urandom(32), "big") % (N - 1) + 1
        control_keys.append(key)
    sets["control_full_entropy"] = {
        "seed_values": None,
        "addresses": [p2pkh_address(k) for k in control_keys],
    }
    return sets


def build_candidate_map(seed_values, key_fn):
    """Build an address to seed map for one attack pipeline.

    Returns the map and the wall seconds spent building it.
    The candidate set is built once per attack pipeline and
    then reused for every generation set it is run against,
    so the per-cell cost is a set lookup, not a re-scan.
    """
    t0 = time.time()
    mapping = {}
    for seed_value in seed_values:
        mapping[p2pkh_address(key_fn(seed_value))] = seed_value
    return mapping, time.time() - t0


def _attack_cell(target_addresses, candidate_map):
    """Count how many target addresses appear in the
    candidate map. Returns (matches, match_rate)."""
    matches = sum(1 for addr in target_addresses
                  if addr in candidate_map)
    return matches, matches / len(target_addresses)


def run_cross_matrix(n_keys, window, seed):
    """Run the 2 attack pipelines against the 3 generation
    sets plus the control, and return the full record.

    Attack A replays timestamps over the known window.
    Attack B enumerates raw seeds over the known reduced
    window. Each attack builds its candidate map once.
    """
    t0 = time.time()
    key_sets = generate_key_sets(n_keys, window, seed)
    gen_seconds = time.time() - t0

    attack_a_seeds = list(range(BASE_TIMESTAMP,
                                BASE_TIMESTAMP + window))
    attack_b_seeds = list(range(RAW_SEED_BASE,
                                RAW_SEED_BASE + window))

    attack_a_map, attack_a_seconds = build_candidate_map(
        attack_a_seeds, wallet_key_at)
    attack_b_map, attack_b_seconds = build_candidate_map(
        attack_b_seeds, key_from_seed)

    cells = {}
    for attack_name, candidate_map in (
            ("attack_a_timestamp_replay", attack_a_map),
            ("attack_b_raw_seed_enumeration", attack_b_map)):
        for gen_name in ("pipeline_a_timestamp",
                         "pipeline_b_raw_seed",
                         "pipeline_a_offset"):
            cell_t0 = time.time()
            matches, rate = _attack_cell(
                key_sets[gen_name]["addresses"], candidate_map)
            cells["%s_vs_%s" % (attack_name, gen_name)] = {
                "matches": matches,
                "targets": n_keys,
                "match_rate": rate,
                "lookup_seconds": time.time() - cell_t0,
            }
    control_t0 = time.time()
    control_matches, control_rate = _attack_cell(
        key_sets["control_full_entropy"]["addresses"], attack_a_map)
    control_seconds = time.time() - control_t0

    attacks = {
        "attack_a_timestamp_replay": {
            "window": window,
            "candidates": len(attack_a_map),
            "build_seconds": attack_a_seconds,
        },
        "attack_b_raw_seed_enumeration": {
            "window": window,
            "candidates": len(attack_b_map),
            "build_seconds": attack_b_seconds,
        },
    }
    matrix = {
        "cells": cells,
        "attacks": attacks,
        "generation_seconds": gen_seconds,
        "control": {
            "attack": "attack_a_timestamp_replay",
            "targets": n_keys,
            "matches": control_matches,
            "match_rate": control_rate,
            "lookup_seconds": control_seconds,
        },
        "total_seconds": time.time() - t0,
    }
    matrix["headline"] = {
        "timestamp_only_scanner_false_negative_rate_vs_raw_seed_keys":
            1.0 - cells["attack_a_timestamp_replay_vs_pipeline_b_raw_seed"]["match_rate"],
        "raw_seed_enumerator_false_negative_rate_vs_timestamp_keys":
            1.0 - cells["attack_b_raw_seed_enumeration_vs_pipeline_a_timestamp"]["match_rate"],
        "timestamp_only_scanner_false_negative_rate_vs_offset_keys":
            1.0 - cells["attack_a_timestamp_replay_vs_pipeline_a_offset"]["match_rate"],
    }
    return matrix


def randstorm_pipeline_mismatch_demo() -> dict:
    t0 = time.time()
    if not STAGED_PATH.exists():
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with the staged driver in the round "
            "workspace, one full cross matrix takes only "
            "minutes at the reduced windows" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed %d"
            % (staged.get("seed"), SEED))
    if staged.get("keys_per_set") != KEYS_PER_SET:
        raise RuntimeError(
            "staged results use %r keys per set, not %d"
            % (staged.get("keys_per_set"), KEYS_PER_SET))
    staged_matrix = staged["cross_matrix"]
    # Small live proof: a 10-key per cell matrix over
    # 200-candidate windows, proving the code path works
    # on this machine without re-running the full staged
    # matrix. The live proof must reproduce the staged
    # pattern (matched pipelines recover everything,
    # mismatched pipelines recover nothing) within the
    # 1e-9 tolerance on the match rates.
    live = run_cross_matrix(DEMO_KEYS_PER_SET, DEMO_WINDOW,
                            SEED + 7)
    live_cells = live["cells"]
    expected_matched = (
        live_cells["attack_a_timestamp_replay_vs_pipeline_a_timestamp"]["match_rate"],
        live_cells["attack_b_raw_seed_enumeration_vs_pipeline_b_raw_seed"]["match_rate"])
    expected_missed = (
        live_cells["attack_a_timestamp_replay_vs_pipeline_b_raw_seed"]["match_rate"],
        live_cells["attack_b_raw_seed_enumeration_vs_pipeline_a_timestamp"]["match_rate"],
        live_cells["attack_a_timestamp_replay_vs_pipeline_a_offset"]["match_rate"])
    for rate in expected_matched:
        if abs(rate - 1.0) > FLOAT_TOLERANCE:
            raise RuntimeError(
                "live proof failed: matched pipeline "
                "recovered rate %.6g, expected 1.0" % rate)
    for rate in expected_missed:
        if abs(rate - 0.0) > FLOAT_TOLERANCE:
            raise RuntimeError(
                "live proof failed: mismatched pipeline "
                "recovered rate %.6g, expected 0.0" % rate)
    if abs(live["control"]["match_rate"] - 0.0) > FLOAT_TOLERANCE:
        raise RuntimeError(
            "live proof failed: control recovered rate "
            "%.6g, expected 0.0" % live["control"]["match_rate"])
    return {
        "seed": SEED,
        "question": (
            "What does a timestamp-only scanner recover when "
            "the keys came from a different pipeline?"),
        "shared_construction": (
            "MWC1616 s0=seed32, s1=seed32 XOR 0x9E3779B9, "
            "multipliers 18273 and 36909, output "
            "((s0 and 0xFFFF) << 16) | (s1 and 0xFFFF); key "
            "is 32 stream bytes modulo (N-1) plus 1; "
            "compressed P2PKH address. Identical to "
            "Experiment 03 and to the companion pure-model "
            "module of this round."),
        "real_spaces": {
            "pure_seed_space": REAL_PURE_SEED_SPACE,
            "timestamp_millisecond_space_2011_2015":
                REAL_TIMESTAMP_MILLISECOND_SPACE,
        },
        "reduced_windows": {
            "staged_window": WINDOW_SECONDS,
            "staged_keys_per_set": KEYS_PER_SET,
            "demo_window": DEMO_WINDOW,
            "demo_keys_per_set": DEMO_KEYS_PER_SET,
            "offset_seconds": OFFSET_SECONDS,
        },
        "cross_matrix": staged_matrix,
        "headline": staged_matrix["headline"],
        "live_proof": live,
        "staged": {
            "path": str(STAGED_PATH),
            "staged_at": staged.get("staged_at"),
            "staged_seconds": staged.get("staged_seconds"),
            "why_staged": staged.get("why_staged"),
        },
        "conclusion": (
            "A timestamp-only scanner recovers every key "
            "from the timestamp pipeline and none from the "
            "raw-seed pipeline or from the mis-centered "
            "window: its false-negative rate on raw-seed "
            "keys is %.4g, and the raw-seed enumerator "
            "misses every timestamp key the same way. "
            "The full-entropy control recovers 0 of %d, so "
            "the recovery comes from the weak generator, "
            "not from the address matching." % (
                staged_matrix["headline"][
                    "timestamp_only_scanner_false_negative_rate_vs_raw_seed_keys"],
                KEYS_PER_SET)),
        "total_seconds": time.time() - t0,
    }


if __name__ == "__main__":
    # The repo root, recomputed here with 4x dirname
    # (round_194 -> signature_forensics -> platforms
    # -> repo root); 3x dirname would resolve to
    # platforms/, not the repo root. Must match the
    # top-level bootstrap that the platform imports
    # above already used.
    _repo_root = os.path.dirname(os.path.dirname(
        os.path.dirname(os.path.dirname(
            os.path.abspath(__file__)))))
    assert _repo_root == _REPO_ROOT, (
        "repo root must resolve 4x dirname up from "
        "round_194/, not 3x (platforms/)")
    _result = randstorm_pipeline_mismatch_demo()
    _matrix = _result["cross_matrix"]
    _cells = _matrix["cells"]
    print("seed %d, A-vs-A %d/%d, A-vs-B %d/%d, A-vs-offset %d/%d, "
          "B-vs-A %d/%d, B-vs-B %d/%d, B-vs-offset %d/%d, "
          "control %d/%d" % (
              _result["seed"],
              _cells["attack_a_timestamp_replay_vs_pipeline_a_timestamp"]["matches"],
              _cells["attack_a_timestamp_replay_vs_pipeline_a_timestamp"]["targets"],
              _cells["attack_a_timestamp_replay_vs_pipeline_b_raw_seed"]["matches"],
              _cells["attack_a_timestamp_replay_vs_pipeline_b_raw_seed"]["targets"],
              _cells["attack_a_timestamp_replay_vs_pipeline_a_offset"]["matches"],
              _cells["attack_a_timestamp_replay_vs_pipeline_a_offset"]["targets"],
              _cells["attack_b_raw_seed_enumeration_vs_pipeline_a_timestamp"]["matches"],
              _cells["attack_b_raw_seed_enumeration_vs_pipeline_a_timestamp"]["targets"],
              _cells["attack_b_raw_seed_enumeration_vs_pipeline_b_raw_seed"]["matches"],
              _cells["attack_b_raw_seed_enumeration_vs_pipeline_b_raw_seed"]["targets"],
              _cells["attack_b_raw_seed_enumeration_vs_pipeline_a_offset"]["matches"],
              _cells["attack_b_raw_seed_enumeration_vs_pipeline_a_offset"]["targets"],
              _matrix["control"]["matches"],
              _matrix["control"]["targets"]))
    print("headline timestamp-only false-negative rate vs raw-seed keys %.4g, "
          "raw-seed false-negative rate vs timestamp keys %.4g" % (
              _matrix["headline"]["timestamp_only_scanner_false_negative_rate_vs_raw_seed_keys"],
              _matrix["headline"]["raw_seed_enumerator_false_negative_rate_vs_timestamp_keys"]))
    print("demo %.1fs" % _result["total_seconds"])
