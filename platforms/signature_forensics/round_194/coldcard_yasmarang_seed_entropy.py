"""Coldcard firmware entropy collapse, Yasmarang software PRNG (Round 194).

Question: Coinkite reports that COLDCARD firmware generated wallet
seeds from 29 March 2021 to 30 July 2026 with MicroPython's Yasmarang
software PRNG instead of the STM32 hardware RNG, leaving about 40 bits
of effective entropy on Mk2 and Mk3 and about 72 bits on Mk4, Mk5, and
Q, against a 128-bit design target. This module implements the
Yasmarang generator exactly as published, models the firmware seed
path with synthetic device and timer state, and measures whether a
synthetic seed is recoverable by enumerating a narrow timer window
with a known device identifier, and whether the same budget fails
when the device identifier is unknown. It also recomputes, from the
measured enumeration rate, how long the full 2^40 and 2^72 spaces
would take, and compares those times with the figures in the
originating analysis.

Verified facts, with sources:

- Coinkite, COLDCARD Seed-Generation Incident Postmortem, 23 November
  2026. Affected window 29 March 2021 (firmware 4.0.1) through 30 July
  2026. Cause: the board configuration defined MICROPY_HW_ENABLE_RNG
  as 0, and the guard in the pinned libNgU code only checked whether
  the setting was defined, not whether its value was true, so rng_get()
  resolved to MicroPython's software generator. Fixed firmware was
  published 31 July 2026. An independent review by Keylabs, published
  15 October 2026, concluded the defect is fully closed in Mk5 5.6.3
  and 5.6.2 and Q 1.5.3Q and 1.5.2Q. A firmware upgrade does not repair
  seeds already created. The only fix is a new seed on clean firmware
  plus full fund migration. Effective entropy is estimated at about 40
  bits (Mk2/Mk3) or about 72 bits (Mk4/Mk5/Q) against the 128-bit
  target. Theft began 29 July 2026. Galaxy Research reported 1,778.84
  BTC stolen from more than 8,600 addresses as of 14 August 2026, and
  8,865 attributed addresses as of 24 August 2026. Coinkite received
  about 300 loss-related support tickets from 242 accounts as of
  18 November 2026.
- Yasmarang algorithm, MicroPython extmod/modrandom.c and
  ports/stm32/rng.c. State is four words: pad (32-bit), n (32-bit),
  d (32-bit), dat (8-bit). MicroPython's module default state is
  pad 0xeda4baba, n 69, d 233, dat 0. Each output step is: pad += dat +
  d * n; pad = (pad << 3) + (pad >> 29); n = pad | 2; d ^= (pad << 31)
  + (pad >> 1); dat ^= (low byte of pad) ^ (d >> 8) ^ 1; output =
  pad ^ (d << 5) ^ (pad >> 18) ^ (dat << 1). All arithmetic is modulo
  2^32, dat modulo 2^8. The STM32 fallback seeds that state once, on
  first use, from pad = low 32 bits of the chip unique identifier XOR
  the SysTick timer value, n = RTC time register, d = RTC sub-second
  register, dat = 0.
- libNgU second stream, ngu/random.c. libngu keeps its own Yasmarang
  instance with fixed constants pad 0x0a8ce26f, n 69, d 233, dat 0,
  and my_random_bytes() XORs each word from rng_get() with one word
  from that fixed stream. Wallet seed generation consumes exactly 32
  bytes from this combined provider, asserts the seed has more than 4
  distinct byte values, and hashes it before use: single SHA-256 at
  firmware 4.1.4, double SHA-256 at the 31 July 2026 hotfix tag.
  Hashing changes the form of the output, it cannot add entropy.
- Mk4, Mk5, and Q boot reseed. On the newer models the libngu stream
  is reseeded at boot with a 32-bit value taken as the first four
  bytes of a double SHA-256 digest of secure-element material, so the
  reseed can contribute at most 32 fresh bits. That is the documented
  basis for the 72-bit figure: about 40 bits from the timer-seeded
  fallback plus at most 32 bits from the boot reseed.

What was verified, and what was not:

- Verified against the primary sources above: the Yasmarang update
  rule and both constant sets, the STM32 fallback seeding
  (identifier XOR SysTick, RTC time, RTC sub-second), the libngu
  XOR of the two streams, the 32-byte consumption, the hash-before-use
  step, the affected window and fix dates, the Keylabs conclusion,
  the Galaxy Research theft figures, and the ticket counts.
- Not verified in the postmortem text read for this round: the
  first-wave figure of 594 BTC from about 500 addresses in 25 minutes
  does not appear in the postmortem, which instead records at least
  328 distinct seed roots reconstructed from the first theft wave.
  That figure is therefore not repeated as established here.
- The postmortem does not publish a bit-level derivation of the 40
  and 72 bit figures. Section 2.3 states they are Coinkite's
  internal estimates, and the 72-bit figure has not been independently
  established. The 40 plus 32 decomposition of the 72-bit figure is
  this module's reconstruction from the published reseed code, not a
  postmortem-published derivation.

Discrepancy disclosed plainly: the 40-bit Mk2/Mk3 estimate is
disputed by independent technical analyses. The postmortem's own
Finding 4 and Appendix A note the 72-bit figure is not independently
established, and independent analyses argue the Mk2/Mk3 searchable
space is smaller than 2^40, because pad is a single 32-bit word
(identifier XOR SysTick), the RTC reads static on a cold boot where
the firmware never starts it, and the identifier bits themselves
carry little information (die coordinates on the wafer). This module
implements the source construction, not the vendor estimate, so its
measurements speak to the construction. The demo window below is
deliberately reduced and does not depend on settling that dispute.

Deliberate reduction: the real Mk2/Mk3 timer space is about 2^40
candidates. The staged enumeration uses a deliberately reduced
20-bit timer window (1,048,576 values) so the experiment finishes in
minutes on this machine. The demo loads the staged results and runs
only a small live 16-bit proof (65,536 values). Every number that
scales to the real space is computed by arithmetic from the measured
rate, never by enumerating the real space.

Mk2/Mk3 versus Mk4/Mk5/Q: the Mk2/Mk3 model has no reseed, so the
seed is a function of the known device identifier and the timer
alone. The Mk4/Mk5/Q model adds an unknown 32-bit boot reseed to the
libngu stream, which multiplies the search space by 2^32, taking it
from about 2^40 to about 2^72. The module shows the reseed changes
the seed and recomputes the exhaustion times for both spaces from
the measured rate.

Synthetic-only scope: every device identifier, timer value, RTC
value, secure-element digest, and seed in this module is synthetic,
invented for this experiment. No real device, no real seed, no victim
data, no real address, no mainnet interaction. The experiment
demonstrates the entropy structure of a published defective
generator, it does not recover anything real.

Measured outcome (staged run, 21 December 2026, total 61.1 seconds;
see the staged JSON shipped beside this module for the full numbers):

- Attack, known device identifier, reduced 20-bit window: the
  synthetic seed was found at timer 700000 after 700,001 candidates
  in 15.115 seconds, a measured rate of 46,310.5 candidates per
  second.
- Control, wrong device identifier, same window and budget: not
  found after 1,048,576 candidates in 21.95 seconds, rate 47,771.6
  candidates per second. The attack depends on the device identifier
  being known.
- Entropy, full 20-bit window: 1,048,576 distinct first output words
  and 1,048,576 distinct full seeds, zero collisions in either,
  measured 20.0000 bits in both, exactly the reduced window size.
  Consecutive first words are strongly related: mean Hamming distance
  3.8015 of 32, minimum 3, maximum 15, 851,968 of 1,048,575 pairs at
  distance 4 or less, zero exact collisions. A follow-up on 20,000
  timers shows the related structure is confined to the first word:
  word 1 averages 14.7756, word 2 averages 15.9609, word 3 averages
  16.0039, word 7 averages 15.9767, against 16 for independent random
  words. The related first word does not create seed collisions.
- Recomputation from the measured rate: exhausting 2^40 takes 274.8
  days at the measured Python rate, 18.3 minutes at 10^9 candidates
  per second, 3.05 hours at 10^8 per second. Exhausting 2^72 takes
  3,231,292,338 years at the measured rate, 149,643 years at 10^9
  per second, 1,496,428 years at 10^8 per second. The originating
  analysis figures check out: 18.3 minutes against about 18 minutes
  (relative difference 0.0181), 3.05 hours against about 3.1 hours
  (relative difference 0.0148), 149,643 years against about 150,000
  years (relative difference 0.0024). No discrepancy in the brief
  figures.
- Mk4/Mk5/Q reseed: the synthetic 32-bit boot reseed value is
  60f7b968, and the reseeded seed differs from the Mk2 seed for the
  same device identifier and timer, confirming the reseed multiplies
  the search space by 2^32, from about 2^40 to about 2^72.
"""

import hashlib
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

# Seed set EXPLICITLY here. Never import SEED from a
# shared module. The value below is the synthetic timer
# value the staged target seed was actually generated
# from, inside the reduced 20-bit window.
SEED = 700000

# Synthetic device and timer model. All values are
# invented for this experiment. DEVICE_ID stands in for
# the low 32 bits of a chip unique identifier, an
# attacker-known fixed value. TIMER_WINDOW_BITS is the
# deliberately reduced timer window (see docstring).
DEVICE_ID = 0x1A2B3C4D
DEVICE_ID_WRONG = 0x5E6F7A8B
TIMER_WINDOW_BITS = 20
TIMER_WINDOW_SIZE = 1 << TIMER_WINDOW_BITS
TIMER_WINDOW_START = 0
LIVE_PROOF_BITS = 16
LIVE_PROOF_SIZE = 1 << LIVE_PROOF_BITS

# Fixed synthetic RTC registers. On Mk2/Mk3 cold boot
# the RTC reads static because the firmware never
# starts it, so these contribute zero unknown bits.
# They are fixed, attacker-known constants here.
RTC_TIME = 0x00120530
RTC_SUBSEC = 0x0000ABCD

# Yasmarang constants from the published sources.
# MICROPYTHON_DEFAULT_PAD is the MicroPython random
# module default. LIBNGU_PAD is the fixed libngu
# second-stream constant. Both share n 69, d 233,
# dat 0.
MASK32 = 0xFFFFFFFF
MASK8 = 0xFF
MICROPYTHON_DEFAULT_PAD = 0xEDA4BABA
LIBNGU_PAD = 0x0A8CE26F
YASMARANG_N_DEFAULT = 69
YASMARANG_D_DEFAULT = 233

# Synthetic secure-element material for the Mk4/Mk5/Q
# reseed model. Invented for this experiment only.
SE_MATERIAL_A = bytes.fromhex("a1b2c3d4e5f60718293a4b5c6d7e8f90")
SE_MATERIAL_B = bytes.fromhex("0f1e2d3c4b5a69788796a5b4c3d2e1f0")

STAGED_PATH = (Path(__file__).resolve().parent
               / "coldcard_yasmarang_seed_entropy_staged.json")


class Yasmarang:
    """Yasmarang PRNG by Ilya Levin, as published in MicroPython.

    State is pad, n, d (32-bit each) and dat (8-bit). The update
    rule is copied from the published C source, in 32-bit
    arithmetic, with no third-party code involved.
    """

    __slots__ = ("pad", "n", "d", "dat")

    def __init__(self, pad, n, d, dat=0):
        self.pad = pad & MASK32
        self.n = n & MASK32
        self.d = d & MASK32
        self.dat = dat & MASK8

    def next_u32(self):
        self.pad = (self.pad + self.dat
                    + (self.d * self.n & MASK32)) & MASK32
        self.pad = ((self.pad << 3) + (self.pad >> 29)) & MASK32
        self.n = self.pad | 2
        self.d ^= ((self.pad << 31) + (self.pad >> 1)) & MASK32
        self.d &= MASK32
        self.dat = (self.dat ^ (self.pad & MASK8)
                    ^ ((self.d >> 8) & MASK8) ^ 1) & MASK8
        return (self.pad ^ ((self.d << 5) & MASK32)
                ^ (self.pad >> 18) ^ (self.dat << 1)) & MASK32


def _fallback_stream(device_id, timer):
    """MicroPython STM32 fallback Yasmarang, seeded on first use.

    pad is the device identifier XOR the timer value, n is the
    RTC time register, d is the RTC sub-second register.
    """
    return Yasmarang(device_id ^ timer, RTC_TIME, RTC_SUBSEC, 0)


def _libngu_stream(reseed=None):
    """libngu fixed Yasmarang stream, optionally boot-reseeded.

    Without a reseed the pad is the published fixed constant.
    With a reseed the pad is the 32-bit reseed value and the
    other state words reset to the published defaults.
    """
    if reseed is None:
        return Yasmarang(LIBNGU_PAD, YASMARANG_N_DEFAULT,
                         YASMARANG_D_DEFAULT, 0)
    return Yasmarang(reseed, YASMARANG_N_DEFAULT,
                     YASMARANG_D_DEFAULT, 0)


def _combined_seed_raw(device_id, timer, reseed=None):
    """32 raw seed bytes from the combined firmware provider.

    Eight words, each the XOR of one word from the fallback
    stream and one word from the libngu stream, little-endian.
    Mirrors the firmware check that the seed holds more than
    4 distinct byte values.
    """
    fallback = _fallback_stream(device_id, timer)
    libngu = _libngu_stream(reseed)
    out = bytearray()
    for _ in range(8):
        word = fallback.next_u32() ^ libngu.next_u32()
        out += word.to_bytes(4, "little")
    raw = bytes(out)
    assert len(set(raw)) > 4, "synthetic seed failed the distinct-bytes check"
    return raw


def _sha256(data):
    return hashlib.sha256(data).hexdigest()


def _sha256d(data):
    return hashlib.sha256(hashlib.sha256(data).digest()).hexdigest()


def _seed_hexes(raw):
    """Final seed hexes under both hash variants in the record.

    Firmware 4.1.4 hashed once, the 31 July 2026 hotfix tag
    hashed twice. Hashing cannot add entropy, so the
    enumeration compares the raw bytes and both hexes are
    reported from the same raw material.
    """
    return {
        "raw_hex": raw.hex(),
        "sha256_hex": _sha256(raw),
        "sha256d_hex": _sha256d(raw),
    }


def _enumerate_timer_window(device_id, target_raw, window_size,
                            start=0, reseed=None):
    """Enumerate timer values ascending, return the first match.

    Each candidate regenerates the full 32 raw bytes and
    compares them with the target. Returns a dict with the
    found timer (or None), candidates tried, wall seconds,
    and the measured candidate rate.
    """
    t0 = time.time()
    found = None
    tried = 0
    for timer in range(start, start + window_size):
        tried += 1
        if _combined_seed_raw(device_id, timer, reseed) == target_raw:
            found = timer
            break
    seconds = time.time() - t0
    rate = tried / seconds if seconds > 0.0 else 0.0
    return {
        "found_timer": found,
        "found": found is not None,
        "candidates_tried": tried,
        "seconds": seconds,
        "candidates_per_second": rate,
    }


def _mk4_reseed_value():
    """Synthetic 32-bit boot reseed from synthetic SE material.

    The first four bytes of the double SHA-256 digest of the
    two synthetic secure-element inputs, as an unsigned
    little-endian 32-bit value.
    """
    digest = hashlib.sha256(
        hashlib.sha256(SE_MATERIAL_A + SE_MATERIAL_B).digest()
    ).digest()
    return int.from_bytes(digest[:4], "little")


def coldcard_yasmarang_seed_entropy_demo():
    """Demo: load the staged results, run a small live proof.

    Returns a dict with int key "seed" (the staged synthetic
    timer seed value), the staged enumeration results, the
    entropy measurement, the Mk2/Mk3 vs Mk4/Mk5/Q comparison,
    the control, a live 16-bit timer-window proof, and
    "total_seconds" (under 60 seconds).
    """
    t0 = time.time()
    with open(STAGED_PATH, "r", encoding="utf-8") as handle:
        staged = json.load(handle)
    assert staged["seed"] == SEED, "staged seed must match SEED"

    # Live proof: regenerate the staged target from SEED and
    # check it against the staged hexes, then enumerate a
    # small 16-bit window to find a live target timer.
    target_raw = _combined_seed_raw(DEVICE_ID, SEED)
    target_hexes = _seed_hexes(target_raw)
    staged_match = (
        target_hexes["raw_hex"] == staged["target"]["raw_hex"]
        and target_hexes["sha256_hex"]
        == staged["target"]["sha256_hex"]
        and target_hexes["sha256d_hex"]
        == staged["target"]["sha256d_hex"])
    live_timer = SEED & (LIVE_PROOF_SIZE - 1)
    live_raw = _combined_seed_raw(DEVICE_ID, live_timer)
    live = _enumerate_timer_window(DEVICE_ID, live_raw,
                                   LIVE_PROOF_SIZE)
    live["target_timer"] = live_timer
    live["target_raw_hex"] = live_raw.hex()
    live["staged_target_match"] = staged_match
    total_seconds = time.time() - t0
    return {
        "seed": SEED,
        "device_id_hex": "%08x" % DEVICE_ID,
        "timer_window_bits": TIMER_WINDOW_BITS,
        "timer_window_size": TIMER_WINDOW_SIZE,
        "target": target_hexes,
        "staged": staged,
        "live_proof": live,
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
    _result = coldcard_yasmarang_seed_entropy_demo()
    print("seed %d, staged found timer %s in %d candidates, "
          "rate %.0f/s, control found %s, live proof %s" % (
              _result["seed"],
              _result["staged"]["enumeration"]["found_timer"],
              _result["staged"]["enumeration"]["candidates_tried"],
              _result["staged"]["enumeration"][
                  "candidates_per_second"],
              _result["staged"]["control"]["found"],
              _result["live_proof"]["found"]))
    print("demo %.1fs" % _result["total_seconds"])
