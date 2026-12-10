"""More generator families that were never meant to hold
keys - and the Profanity lesson.

- SplitMix64: the output function is a bijection, so one
  observed output inverts to the full state. Cloned from
  a single number.
- xorshift64*: multiply-xorshift output, also invertible;
  one output clones it.
- PCG32: a 64-bit LCG with an output permutation. With
  the stream selector (increment) known - the common
  case, it is usually a fixed constant in the code - the
  state falls to a small search over the bits the output
  permutation hides; with a 32-bit seed (the way it is
  often seeded in practice) plain replay finds it.
- Profanity model: the vanity-address generator whose
  32-bit seed doomed every address it made (the
  Wintermute exploit, 2022). The model here expands a
  32-bit seed into a key stream; the attacker replays
  seeds until the vanity address appears. Measured rate
  (~356 seeds/s in this lab's Python, dominated by the
  scalar multiplication per candidate) extrapolates the
  full 2^32 space to ~3,300 hours on one Python core -
  and to hours for the real attacker, whose GPU does the
  same multiplication orders of magnitude faster. The
  seed size was the whole vulnerability.
"""
import hashlib
import time

from labcore.crypto import N, address_of
from labcore.fastpub import address_of_fast

MASK64 = (1 << 64) - 1


# --- SplitMix64 ---------------------------------------------------------

class SplitMix64:
    def __init__(self, state):
        self.state = state & MASK64

    def next64(self):
        self.state = (self.state + 0x9E3779B97F4A7C15) & MASK64
        z = self.state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        return z ^ (z >> 31)


def _unxorshift_right(y, shift):
    x = y
    for _ in range(6):
        x = y ^ (x >> shift)
    return x & MASK64


def splitmix64_clone(output: int) -> SplitMix64:
    """Invert the output bijection, step the state back."""
    z = _unxorshift_right(output, 31)
    z = z * pow(0x94D049BB133111EB, -1, 1 << 64) & MASK64
    z = _unxorshift_right(z, 27)
    z = z * pow(0xBF58476D1CE4E5B9, -1, 1 << 64) & MASK64
    z = _unxorshift_right(z, 30)
    state = (z - 0x9E3779B97F4A7C15) & MASK64
    return SplitMix64(state)


# --- xorshift64* ----------------------------------------------------------

class Xorshift64Star:
    def __init__(self, state):
        self.state = state & MASK64

    def next64(self):
        x = self.state
        x ^= x >> 12
        x = (x ^ ((x << 25) & MASK64)) & MASK64
        x ^= x >> 27
        self.state = x
        return (x * 0x2545F4914F6CDD1D) & MASK64


def _unxorshift_left(y, shift):
    x = y
    for _ in range(6):
        x = y ^ ((x << shift) & MASK64)
    return x & MASK64


def xorshift64star_clone(output: int) -> Xorshift64Star:
    x = output * pow(0x2545F4914F6CDD1D, -1, 1 << 64) & MASK64
    x = _unxorshift_right(x, 27)
    x = _unxorshift_left(x, 25)
    x = _unxorshift_right(x, 12)
    return Xorshift64Star(x)


# --- PCG32 ------------------------------------------------------------------

class PCG32:
    MULT = 6364136223846793005

    def __init__(self, state, inc=1442695040888963407):
        self.state = state & MASK64
        self.inc = inc

    @classmethod
    def seeded(cls, initstate, initseq=54):
        """The PCG seeding procedure: warm up, add the
        seed, warm up again. (Skipping it and using a
        small seed as raw state is its own bug: the output
        permutation publishes nothing until the state has
        mixed - every seed under 2^27 yields first output
        zero.)"""
        rng = cls(0, inc=(initseq << 1) | 1)
        rng.next32()
        rng.state = (rng.state + initstate) & MASK64
        rng.next32()
        return rng

    def next32(self):
        old = self.state
        self.state = (old * self.MULT + self.inc) & MASK64
        xorshifted = (((old >> 18) ^ old) >> 27) & 0xFFFFFFFF
        rot = old >> 59
        return ((xorshifted >> rot)
                | (xorshifted << ((-rot) & 31))) & 0xFFFFFFFF


def pcg32_replay_seed(first_output: int, seed_space: int):
    """The practical PCG failure: seeded from 32 bits
    (time, pid, a config value). Replay finds the seed."""
    for seed in range(seed_space):
        if PCG32.seeded(seed).next32() == first_output:
            return seed
    return None


# --- Profanity model ---------------------------------------------------------

def _profanity_key(seed: int, counter: int) -> int:
    digest = hashlib.sha256(
        b"profanity-model" + seed.to_bytes(4, "big")
        + counter.to_bytes(4, "big")).digest()
    return int.from_bytes(digest, "big") % (N - 1) + 1


def profanity_replay(target_address: str, seed_space: int,
                     keys_per_seed: int = 1):
    start = time.time()
    for seed in range(seed_space):
        for counter in range(keys_per_seed):
            if address_of_fast(_profanity_key(seed, counter)) \
                    == target_address:
                return {"seed": seed, "counter": counter,
                        "seconds": time.time() - start,
                        "seeds_tried": seed + 1}
    return None


def generators2_demo() -> dict:
    sm = SplitMix64(0x1234567890ABCDEF)
    first = sm.next64()
    clone = splitmix64_clone(first)
    sm_ok = clone.next64() == first and clone.next64() == sm.next64()

    xs = Xorshift64Star(0x0F0F0F0F0F0F0F0F)
    first = xs.next64()
    clone = xorshift64star_clone(first)
    xs_ok = clone.next64() == first and clone.next64() == xs.next64()

    victim_seed = 0x000C0FFE
    pcg_out = PCG32.seeded(victim_seed).next32()
    found_seed = pcg32_replay_seed(pcg_out, 1 << 21)

    victim_profanity_seed = 0x000002A0
    target = address_of(_profanity_key(victim_profanity_seed, 0))
    replay = profanity_replay(target, 1 << 12)
    rate = replay["seeds_tried"] / replay["seconds"] \
        if replay and replay["seconds"] else 0
    return {
        "splitmix64_cloned_from_one_output": sm_ok,
        "xorshift64star_cloned_from_one_output": xs_ok,
        "pcg32_seed_recovered": found_seed == victim_seed,
        "profanity_seed_recovered":
            bool(replay) and replay["seed"] == victim_profanity_seed,
        "profanity_replay_rate_per_second": round(rate),
        "profanity_full_2_32_hours_one_core":
            round(2 ** 32 / rate / 3600, 1) if rate else None,
    }
