"""Family: java.util.Random - a 48-bit LCG wearing a
general-purpose costume.

Java's default Random is a linear congruential generator:

    state = (state * 0x5DEECE66D + 0xB) mod 2^48
    next(bits) returns the top `bits` of the new state

48 bits of state, and nextInt() publishes the top 32 of
them. Two consecutive nextInt() outputs therefore leave
only 16 unknown bits of the internal state: try all
65,536 completions, advance each one step, and keep the
one whose next output matches. From that moment the
generator is cloned - every past and future output is
computable, which is why java.util.Random is documented
as not cryptographically secure, and why anything
wallet-shaped built on it falls to an observer of two
innocent-looking outputs (a session id, a nonce, a
"random" filename).

Demo shape (the Milk Sad lesson, one family over): a
victim wallet draws its private key from the same Random
instance that also served two public nextInt() values.
The observer clones the state from those two values and
predicts the key stream exactly.
"""
import hashlib

from labcore.crypto import N
from labcore.fastpub import address_of_fast

MULT = 0x5DEECE66D
ADD = 0xB
MASK48 = (1 << 48) - 1


class JavaRandom:
    """java.util.Random, faithfully reimplemented."""

    def __init__(self, seed: int):
        self.state = (seed ^ MULT) & MASK48

    def next(self, bits: int) -> int:
        self.state = (self.state * MULT + ADD) & MASK48
        return self.state >> (48 - bits)

    def next_int(self) -> int:
        v = self.next(32)
        return v - (1 << 32) if v >= (1 << 31) else v

    def next_long(self) -> int:
        hi = self.next_int()
        lo = self.next_int()
        v = ((hi & 0xFFFFFFFF) << 32) | (lo & 0xFFFFFFFF)
        return v - (1 << 64) if v >= (1 << 63) else v


def _unsigned(v: int) -> int:
    return v & 0xFFFFFFFF


def clone_from_two_ints(first: int, second: int) -> JavaRandom:
    """Recovers the full state from two consecutive
    nextInt() outputs by exhausting the 16 hidden bits.
    Returns a generator positioned just after `second`."""
    target_top = _unsigned(second)
    for low in range(1 << 16):
        state = ((_unsigned(first) << 16) | low) & MASK48
        nxt = (state * MULT + ADD) & MASK48
        if (nxt >> 16) == target_top:
            clone = JavaRandom(0)
            clone.state = nxt
            return clone
    raise ValueError("outputs are not consecutive nextInt() values")


def _key_from_stream(rng: JavaRandom) -> int:
    material = b"".join(
        (rng.next_long() & 0xFFFFFFFFFFFFFFFF).to_bytes(8, "big")
        for _ in range(4))
    return int.from_bytes(hashlib.sha256(material).digest(),
                          "big") % (N - 1) + 1


def java_random_demo() -> dict:
    victim = JavaRandom(0xC0FFEE)
    observed = [victim.next_int(), victim.next_int()]
    victim_key = _key_from_stream(victim)
    victim_address = address_of_fast(victim_key)

    clone = clone_from_two_ints(*observed)
    predicted_key = _key_from_stream(clone)
    return {"observed": observed,
            "key_recovered": predicted_key == victim_key,
            "address_match": address_of_fast(predicted_key)
            == victim_address,
            "candidates_tried": 1 << 16}
