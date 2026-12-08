#!/usr/bin/env python3
"""Experiment 03 - Mini Randstorm reproduction (SYNTHETIC, OFFLINE).

Question: how did 2011-2015 browser wallets end up predictable?

This lab implements MWC1616, the multiply-with-carry generator that
powered V8's Math.random() in that era, in the simplified form used in
public Randstorm write-ups:

    s0 = 18273 * (s0 & 0xFFFF) + (s0 >> 16)
    s1 = 36909 * (s1 & 0xFFFF) + (s1 >> 16)
    x  = ((s0 & 0xFFFF) << 16) | (s1 & 0xFFFF)     (one 32-bit output)

A "2012 web wallet" in this lab seeds the generator from a Unix
timestamp, draws bytes, and turns them into a private key. An
"attacker" who only knows the victim created the wallet inside a
small time window replays every second in that window and re-derives
the same key. The lab wallet is synthetic and holds nothing.

This is a teaching model of the *class* of bug. Real Randstorm
involved additional layers (JSBN SecureRandom's entropy pool and RC4
output stage, browser/version differences) documented in
docs/RDK03-BEDAH-LENGKAP.md Bagian 7.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from secp256k1_lab import N, p2pkh_address  # noqa: E402


class MWC1616:
    """Multiply-with-carry generator with two 16-bit-ish states.
    Total internal state seeded here: 32 bits. That is the point."""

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


def wallet_key_at(timestamp):
    """The lab's '2012 web wallet': seed = creation timestamp."""
    gen = MWC1616(timestamp)
    return int.from_bytes(gen.key_bytes(), "big") % (N - 1) + 1


def main():
    print("=== Determinism check: same seed, same stream ===")
    a, b = MWC1616(1325376000), MWC1616(1325376000)
    seq_a = [a.next_u32() for _ in range(4)]
    seq_b = [b.next_u32() for _ in range(4)]
    print(f"  stream A: {[hex(x) for x in seq_a]}")
    print(f"  identical for same seed: {seq_a == seq_b}")

    print("\n=== Lab creates a '2012 wallet' at a secret second ===")
    secret_ts = 1325376000 + 777  # 2012-01-01 00:00:00 UTC + 777 s
    victim_key = wallet_key_at(secret_ts)
    victim_addr = p2pkh_address(victim_key)
    print(f"  lab wallet address: {victim_addr} (synthetic, never funded)")

    print("\n=== Replay attack: try every second in a +/-1000 s window ===")
    found = None
    tried = 0
    for ts in range(1325376000 - 1000, 1325376000 + 1001):
        tried += 1
        if p2pkh_address(wallet_key_at(ts)) == victim_addr:
            found = ts
            break
    print(f"  found after {tried} candidates: timestamp = {found}, "
          f"key match = {wallet_key_at(found) == victim_key}")

    print("\n=== The scale lesson ===")
    print("  Window searched here: 2,001 seconds.")
    print("  Full Randstorm-era window (2011-2015): ~157 million seconds,")
    print("  and each second only needs ONE replay - versus 2^256 keys for")
    print("  a wallet whose seed was truly random. Time became the keyspace.")


if __name__ == "__main__":
    main()
