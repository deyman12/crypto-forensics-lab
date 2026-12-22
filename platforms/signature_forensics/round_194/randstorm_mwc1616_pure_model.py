"""Pure MWC1616 model for the 2011 to 2015 browser wallet weakness (Round 194).

Question: Experiment 03 models the weakness with a timestamp seed,
replaying every second in a small window around a known creation time.
How far does the pure generator go on its own, when the private key is
derived from a raw 32-bit MWC1616 seed instead of a timestamp, and how
long would the full seed space and the full timestamp-millisecond space
take to enumerate at a measured rate?

Verified facts, with sources:

- Unciphered published the disclosure on 14 November 2023, after about
  22 months of coordinated disclosure.
- The root is the SecureRandom() function in the JSBN library used by
  the era JavaScript wallet library until March 2014, which filled its
  entropy pool from the era browsers' Math.random().
- There is no CVE for this weakness, because it is a collection of bugs
  across libraries and browsers, not one versioned product.
- The MWC1616 label is verified: Math.random() in the era V8 Chrome
  engine was implemented as MWC1616, a multiply-with-carry generator
  with an effective state of about 32 bits.
- The vulnerable window is 2011 to 2015.
- Unciphered estimated about 1.4 million BTC in potentially affected
  wallets, and estimated only 3 to 5 percent of those wallets were
  practically attackable.
- The timestamp-millisecond keyspace spans 1293840000.0 to
  1451606399.0 epoch seconds (1 January 2011 00:00:00 UTC to
  31 December 2015 23:59:59 UTC), a width of 157,766,399 seconds,
  about 1.58 x 10^11 candidates at one candidate per millisecond.

What this module does:

- It reuses the MWC1616 generator from Experiment 03 exactly
  (s0 = seed32, s1 = seed32 ^ 0x9E3779B9, multipliers 18273 and 36909,
  output ((s0 & 0xFFFF) << 16) | (s1 & 0xFFFF)), and the same key
  derivation (32 stream bytes, mod (N - 1), plus 1), so the pure-seed
  model and the timestamp-seeded model share the generator and differ
  only in how the seed is chosen.
- It builds a synthetic address list (100 addresses from pure MWC1616
  seeds in a known reduced window, 100 from timestamp-seeded keys in a
  known window), enumerates the pure-seed window against that list,
  measures the candidate rate and the matching speed, and recomputes
  the time to exhaust the full 2^32 pure seed space and the full
  1.58 x 10^11 timestamp-millisecond space at the measured rate and at
  10^6, 10^7, and 10^8 candidates per second.
- It measures the per-candidate cost breakdown (MWC1616 stream
  generation versus elliptic curve address derivation) on a small
  sample, so the extrapolation is grounded in a measured rate.

Deliberate window reductions, stated plainly:

- The staged pure-seed window is 2^16 seeds (65,536), not the full
  2^32 (about 4.29 x 10^9). The staged timestamp window is 2,000
  seconds, not the full 2011 to 2015 span (157,766,399 seconds).
  The reductions exist because the lab's pure-Python address
  derivation runs at roughly 10^2 candidates per second, so the full
  spaces cannot be enumerated here. The full-space times in the
  keyspace table are extrapolations from the measured rate, not
  measurements.
- The demo loads the staged results and runs only a small live proof
  (a 2,048-seed enumeration) to prove the code path works.

Qualification, important:

- The "one candidate per millisecond" model is a simplification. The
  real pipeline is MWC1616 state, then pool filling, then RC4
  stirring, then key derivation. Candidates per millisecond depend on
  how many times Math.random() was called and how the pool was
  filled, and that varies by browser, version, and site. The
  disclosure authors wrote that an attacker usually needs something
  generated from Math.random() at wallet creation time, usually the
  wallet GUID or IV, and that reduces the work to about 32 to 64
  bits. A scanner using only timestamps without a GUID or IV anchor
  produces many false negatives.

Scope: synthetic wallets only. No live network access, no balance
checks, no real target lists, no real addresses. Every address in
this module is derived from a synthetic seed chosen by the lab.

No computed float is ever compared with exact equality in this
module: every float comparison against a reference uses an absolute
tolerance of 1e-9 (wider where the reference itself is rounded).
"""

import json
import os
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

# The secp256k1 helpers live in tools/, which has no
# package marker, so it is added to sys.path the way
# Experiment 03 does it (parents[2] / "tools").
_TOOLS_DIR = os.path.join(_REPO_ROOT, "tools")
if _TOOLS_DIR not in sys.path:
    sys.path.insert(0, _TOOLS_DIR)

from secp256k1_lab import N, p2pkh_address  # noqa: E402

# Seed set EXPLICITLY here. Never import SEED from a
# shared module. The value below is the staged
# synthetic pure-seed value: PURE_WINDOW_BASE plus
# 12345, inside the staged 2^16 window.
SEED = 0x20003039

# Pure-seed window, deliberately reduced (see the
# module docstring): 2^16 seeds starting at
# 0x20000000. The full pure seed space is 2^32.
PURE_WINDOW_BASE = 0x20000000
PURE_WINDOW_SIZE = 65536
PURE_SEED_SPACE = 2 ** 32

# Timestamp window, deliberately reduced: 2,000
# seconds starting at 2012-01-01 00:00:00 UTC. The
# full 2011 to 2015 span is 157,766,399 seconds.
TIMESTAMP_BASE = 1325376000
TIMESTAMP_WINDOW_SECONDS = 2000

# Full timestamp-millisecond keyspace, from the
# verified disclosure figures: 1293840000.0 to
# 1451606399.0 epoch seconds, width 157,766,399
# seconds, one candidate per millisecond.
TIMESTAMP_RANGE_START = 1293840000.0
TIMESTAMP_RANGE_END = 1451606399.0
TIMESTAMP_RANGE_SECONDS = 157766399
TIMESTAMP_MS_CANDIDATES = 157766399000

# Synthetic address list sizes used by the staged
# driver: 100 pure-seed addresses plus 100
# timestamp-seeded addresses.
SYNTHETIC_PURE_COUNT = 100
SYNTHETIC_TIMESTAMP_COUNT = 100

# Live-proof enumeration size in the demo: 2,048
# pure seeds from PURE_WINDOW_BASE. At the measured
# rate this takes roughly 15 seconds, inside the
# 60 second demo cap.
DEMO_LIVE_PROOF_SEEDS = 2048

# Tolerance for every float comparison against a
# reference in this module. Load-bearing: computed
# floats must never be compared with exact equality.
FLOAT_TOLERANCE = 1e-9

# The staged enumeration results ship with the module.
# The demo loads the shipped file, so it also runs on
# CI, where the goal workspace does not exist.
STAGED_PATH = (Path(__file__).resolve().parent
               / "randstorm_mwc1616_pure_model_staged.json")

# Reference rates for the keyspace table, in
# candidates per second.
REFERENCE_RATES = (1000000.0, 10000000.0, 100000000.0)


def _ordinal_suffix(n):
    """Ordinal suffix for a positive integer: 1st, 2nd,
    3rd, 4th, 11th, 12th, 13th, 21st, 22nd, 23rd, 43rd.
    The 11/12/13 teens always take "th"."""
    if 10 <= (n % 100) <= 20:
        return "th"
    return {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")


def _ordinal(n):
    """Full ordinal string for a positive integer, e.g.
    "43rd"."""
    return "%d%s" % (n, _ordinal_suffix(n))


class MWC1616:
    """Multiply-with-carry generator with two 16-bit-ish states.
    Total internal state seeded here: 32 bits. Copied from
    Experiment 03 unchanged, so the two models share the
    generator and differ only in how the seed is chosen."""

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


def pure_key_from_seed(seed32):
    """Private key from a raw 32-bit MWC1616 seed: 32
    stream bytes, mod (N - 1), plus 1. Same stream
    construction as Experiment 03."""
    gen = MWC1616(seed32)
    return int.from_bytes(gen.key_bytes(), "big") % (N - 1) + 1


def wallet_key_at(timestamp):
    """The lab's timestamp-seeded wallet, as in
    Experiment 03: seed = creation timestamp."""
    gen = MWC1616(timestamp)
    return int.from_bytes(gen.key_bytes(), "big") % (N - 1) + 1


def pure_address_from_seed(seed32):
    """Synthetic P2PKH address for a raw 32-bit seed."""
    return p2pkh_address(pure_key_from_seed(seed32))


def timestamp_address_at(timestamp):
    """Synthetic P2PKH address for a timestamp seed."""
    return p2pkh_address(wallet_key_at(timestamp))


def _format_duration(seconds):
    """Human readable duration for a number of seconds,
    picking the largest unit that keeps the value
    readable. Pure formatting, no comparison of
    computed floats for equality."""
    if seconds < 60.0:
        return "%.1f seconds" % seconds
    if seconds < 3600.0:
        return "%.2f minutes" % (seconds / 60.0)
    if seconds < 86400.0:
        return "%.2f hours" % (seconds / 3600.0)
    if seconds < 31557600.0:
        return "%.2f days" % (seconds / 86400.0)
    return "%.2f years" % (seconds / 31557600.0)


def _exhaustion_seconds(candidates, rate_per_second):
    """Seconds to enumerate a candidate count at a
    given rate. Pure division, no float equality."""
    return candidates / rate_per_second


def keyspace_time_table(measured_rate_per_second):
    """Recompute the exhaustion times for the full pure
    2^32 seed space and the full 1.58 x 10^11
    timestamp-millisecond space, at the measured rate
    and at 10^6, 10^7, and 10^8 candidates per second.
    Returns a dict of seconds plus readable strings."""
    table = {}
    for label, candidates in (
            ("pure_2_32_seed_space", PURE_SEED_SPACE),
            ("timestamp_millisecond_space", TIMESTAMP_MS_CANDIDATES)):
        entry = {"candidates": candidates}
        entry["seconds_at_measured_rate"] = _exhaustion_seconds(
            candidates, measured_rate_per_second)
        entry["readable_at_measured_rate"] = _format_duration(
            entry["seconds_at_measured_rate"])
        for rate in REFERENCE_RATES:
            key = "seconds_at_%.0g_per_second" % rate
            entry[key] = _exhaustion_seconds(candidates, rate)
            entry["readable_at_%.0g_per_second" % rate] = (
                _format_duration(entry[key]))
        table[label] = entry
    return table


def randstorm_mwc1616_pure_model_demo() -> dict:
    t0 = time.time()
    if not STAGED_PATH.exists():
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged_b1.py (Round 194 "
            "workspace, b1/)" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed %r"
            % (staged.get("seed"), SEED))
    if staged.get("pure_window_size") != PURE_WINDOW_SIZE:
        raise RuntimeError(
            "staged results cover a pure window of %r "
            "seeds, not %r; re-run run_staged_b1.py"
            % (staged.get("pure_window_size"), PURE_WINDOW_SIZE))

    # ---- Live proof 1: determinism. Same seed, same
    # stream, first four outputs identical. ----
    gen_a = MWC1616(SEED)
    gen_b = MWC1616(SEED)
    seq_a = [gen_a.next_u32() for _ in range(4)]
    seq_b = [gen_b.next_u32() for _ in range(4)]
    determinism = seq_a == seq_b

    # ---- Live proof 2: the staged seed reproduces its
    # staged address through the live code path. ----
    staged_seed_address = None
    for found in staged["pure_enumeration"]["found"]:
        if found["seed"] == SEED:
            staged_seed_address = found["address"]
            break
    if staged_seed_address is None:
        raise RuntimeError(
            "staged results do not contain the demo seed "
            "%r among the found pure seeds" % SEED)
    live_seed_address = pure_address_from_seed(SEED)
    seed_reproduces = live_seed_address == staged_seed_address

    # ---- Live proof 3: small live enumeration. 2,048
    # pure seeds from the window base, matched against
    # the staged found set, to prove the enumeration
    # code path works without re-running the full
    # staged window. ----
    staged_found = {
        found["seed"]: found["address"]
        for found in staged["pure_enumeration"]["found"]}
    live_t0 = time.time()
    live_matches = []
    live_candidates = 0
    for seed in range(PURE_WINDOW_BASE,
                      PURE_WINDOW_BASE + DEMO_LIVE_PROOF_SEEDS):
        live_candidates += 1
        address = pure_address_from_seed(seed)
        if seed in staged_found:
            if address != staged_found[seed]:
                raise RuntimeError(
                    "live enumeration address for seed %r "
                    "does not match the staged address" % seed)
            live_matches.append({"seed": seed, "address": address})
    live_proof_seconds = time.time() - live_t0
    live_proof_rate = live_candidates / live_proof_seconds

    # ---- Recomputed keyspace table, from the staged
    # measured rate, recomputed live here. ----
    measured_rate = staged["pure_enumeration"][
        "candidates_per_second"]
    table = keyspace_time_table(measured_rate)

    # ---- Cross-check the recomputed table against the
    # staged table, within tolerance. ----
    staged_table = staged["keyspace_time_table"]
    table_matches_staged = True
    for label in table:
        for key, value in table[label].items():
            if isinstance(value, (int, float)):
                staged_value = staged_table[label][key]
                if abs(value - staged_value) > FLOAT_TOLERANCE * max(
                        1.0, abs(staged_value)):
                    table_matches_staged = False
    if not table_matches_staged:
        raise RuntimeError(
            "recomputed keyspace table does not match the "
            "staged table within tolerance; the staged "
            "file is stale")

    # ---- Cross-check the recomputed reference-rate
    # figures against the disclosure figures, within a
    # 2 percent tolerance. The disclosure figures are
    # rounded to two significant figures ("about 1.8
    # days", "about 26 minutes"), so a 1 percent band
    # would flag pure rounding: the exact recomputation
    # is 1.826 days and 26.29 minutes. ----
    pure_entry = table["pure_2_32_seed_space"]
    ts_entry = table["timestamp_millisecond_space"]
    reference_checks = {
        "pure_2_32_at_1e6_per_second_hours": {
            "recomputed_seconds": pure_entry[
                "seconds_at_1e+06_per_second"],
            "reference_seconds": 1.2 * 3600.0,
        },
        "timestamp_ms_at_1e6_per_second_days": {
            "recomputed_seconds": ts_entry[
                "seconds_at_1e+06_per_second"],
            "reference_seconds": 1.8 * 86400.0,
        },
        "timestamp_ms_at_1e7_per_second_hours": {
            "recomputed_seconds": ts_entry[
                "seconds_at_1e+07_per_second"],
            "reference_seconds": 4.4 * 3600.0,
        },
        "timestamp_ms_at_1e8_per_second_minutes": {
            "recomputed_seconds": ts_entry[
                "seconds_at_1e+08_per_second"],
            "reference_seconds": 26.0 * 60.0,
        },
    }
    for check in reference_checks.values():
        diff = abs(check["recomputed_seconds"]
                   - check["reference_seconds"])
        check["relative_difference"] = (
            diff / check["reference_seconds"])
        check["matches_reference_within_2_percent"] = (
            check["relative_difference"] <= 0.02)

    total_seconds = time.time() - t0
    return {
        "seed": SEED,
        "pure_window_base": PURE_WINDOW_BASE,
        "pure_window_size": PURE_WINDOW_SIZE,
        "timestamp_base": TIMESTAMP_BASE,
        "timestamp_window_seconds": TIMESTAMP_WINDOW_SECONDS,
        "determinism_same_seed_same_stream": determinism,
        "staged_seed_address_reproduces_live": seed_reproduces,
        "live_proof": {
            "seeds_enumerated": live_candidates,
            "seconds": live_proof_seconds,
            "candidates_per_second": live_proof_rate,
            "matches_found": len(live_matches),
            "matches": live_matches,
        },
        "staged": staged,
        "keyspace_time_table": table,
        "keyspace_table_matches_staged": table_matches_staged,
        "reference_figure_checks": reference_checks,
        "total_seconds": total_seconds,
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
    _result = randstorm_mwc1616_pure_model_demo()
    _pure = _result["staged"]["pure_enumeration"]
    _table = _result["keyspace_time_table"]
    print("seed %d, pure window %d seeds in %.1fs at %.1f/s, "
          "%d matches, first match after %d candidates" % (
              _result["seed"],
              _pure["candidates_tried"],
              _pure["elapsed_seconds"],
              _pure["candidates_per_second"],
              _pure["matches_found"],
              _pure["candidates_to_first_match"]))
    print("pure 2^32 at measured rate %s, at 1e6/s %s; "
          "timestamp-ms at measured rate %s, at 1e6/s %s" % (
              _table["pure_2_32_seed_space"][
                  "readable_at_measured_rate"],
              _table["pure_2_32_seed_space"][
                  "readable_at_1e+06_per_second"],
              _table["timestamp_millisecond_space"][
                  "readable_at_measured_rate"],
              _table["timestamp_millisecond_space"][
                  "readable_at_1e+06_per_second"]))
    print("demo %.1fs" % _result["total_seconds"])
