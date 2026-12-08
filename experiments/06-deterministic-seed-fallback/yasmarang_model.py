#!/usr/bin/env python3
"""Experiment 06 - The deterministic seed fallback (Coldcard pattern).

A faithful *model* of the failure documented in Coinkite's
postmortem of the COLDCARD seed-generation flaw (report section
8.5), built from the public technical analyses of that incident:

- The device believed it was querying a hardware RNG. The symbol
  it called actually resolved to Yasmarang, MicroPython's software
  PRNG (algorithm by Ilya Levin, public domain; reproduced here
  exactly as published in MicroPython's modrandom.c).
- That generator's starting state was seeded from non-secret
  inputs: the chip unique ID XOR the SysTick counter, plus the
  RTC time/subsecond registers.
- A second Yasmarang copy in the support library started from a
  HARD-CODED state (pad = 0x0a8ce26f, n = 69, d = 233) - identical
  on every device of the affected models - and its output was
  XORed into the seed bytes. A mask everyone can recompute adds
  zero entropy.
- Vendor estimate of the result: ~40 bits of effective entropy
  instead of the designed 128.

This lab models the structure with its own synthetic device:
known chip ID, known RTC date, and one unknown - the SysTick
value at seed creation, searched over a small window. The lab
'device' creates a real BIP39 mnemonic through this path, and the
'replay' then re-derives it from public inputs alone.

This is a structural model for education, not a reproduction of
any shipped firmware and not a tool against real devices: real
firmware mixed additional draws and models differ in detail.
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "experiments" / "05-own-mnemonic-recovery"))
from recover_mnemonic import first_bip44_address, mnemonic_from_entropy  # noqa: E402

M32 = 0xFFFFFFFF


class Yasmarang:
    """Exact port of MicroPython's Yasmarang (Ilya Levin, public
    domain), as published in extmod/modrandom.c."""

    def __init__(self, pad, n, d, dat=0):
        self.pad, self.n, self.d, self.dat = pad & M32, n & M32, d & M32, dat & 0xFF

    def next_u32(self):
        self.pad = (self.pad + self.dat + self.d * self.n) & M32
        self.pad = ((self.pad << 3) + (self.pad >> 29)) & M32
        self.n = self.pad | 2
        self.d ^= ((self.pad << 31) + (self.pad >> 1)) & M32
        self.dat ^= (self.pad ^ (self.d >> 8) ^ 1) & 0xFF
        return (self.pad ^ (self.d << 5) ^ (self.pad >> 18)
                ^ (self.dat << 1)) & M32


def libngu_stream(n_words):
    """The support library's copy: hard-coded starting state,
    identical on every affected device."""
    gen = Yasmarang(0x0A8CE26F, 69, 233)
    return [gen.next_u32() for _ in range(n_words)]


def device_entropy(chip_uid, systick, rtc_tr, rtc_ssr, n_bytes=16):
    """Model of the affected seed path: MicroPython Yasmarang
    seeded by (chip UID XOR SysTick, RTC time, RTC subseconds),
    XORed word-by-word with the hard-coded library stream."""
    gen = Yasmarang(chip_uid ^ systick, rtc_tr, rtc_ssr)
    mask = libngu_stream(n_bytes // 4)
    out = bytearray()
    for i in range(n_bytes // 4):
        out += (gen.next_u32() ^ mask[i]).to_bytes(4, "big")
    return bytes(out)


def main():
    print("=== The mask that adds nothing ===")
    a, b = libngu_stream(4), libngu_stream(4)
    print(f"  library stream, device A: {[hex(x) for x in a]}")
    print(f"  library stream, device B: {[hex(x) for x in b]}")
    print(f"  identical on every device: {a == b}")

    print("\n=== A lab 'device' creates its wallet ===")
    chip_uid = 0x1A2B3C4D          # treated as public, per the analyses
    rtc_tr, rtc_ssr = 0x123456, 0x0100   # device clock: known date/time
    secret_systick = 1234          # the only unknown: timer at creation
    entropy = device_entropy(chip_uid, secret_systick, rtc_tr, rtc_ssr)
    words = mnemonic_from_entropy(entropy)
    target = first_bip44_address(words)
    print(f"  device mnemonic: {' '.join(words)}")
    print(f"  first BIP44 address: {target} (synthetic, never funded)")

    print("\n=== Replay from public inputs + a timer window ===")
    found = None
    for systick in range(0, 3000):
        cand = mnemonic_from_entropy(
            device_entropy(chip_uid, systick, rtc_tr, rtc_ssr))
        if first_bip44_address(cand) == target:
            found = systick
            break
    print(f"  searched SysTick values 0..2999; found at {found} "
          f"(match: {found == secret_systick})")
    print("\nLesson: the seed *looked* like 128 bits. Its true inputs were")
    print("a public chip ID, a clock, and a millisecond timer - about 40")
    print("bits on the affected models by the vendor's own estimate.")
    print("Hashing or XOR-masking a weak stream cannot add entropy that")
    print("was never there.")


if __name__ == "__main__":
    main()
