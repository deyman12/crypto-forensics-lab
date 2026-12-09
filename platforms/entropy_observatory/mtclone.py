"""Mersenne Twister state cloning (the Milk Sad family,
done properly).

Experiment 03 modelled a small LCG-class generator. The
Milk Sad / Trust Wallet failures were a different animal:
MT19937 seeded with 32 bits of time. Two independent facts
make MT devastating as a key generator:

1. Its effective seed entropy was 32 bits (covered by the
   registry's replay families).
2. MT is not cryptographically secure even with a good
   seed: 624 consecutive outputs determine the full state
   by *untempering* — every tempering step is a bijection
   on 32-bit words and can be inverted exactly. After
   cloning, all future outputs are known.

This module implements MT19937 from the reference
algorithm, inverts the tempering, clones the state from
624 outputs, and predicts the continuation — verified
against the generator itself.
"""

N_MT, M_MT = 624, 397
MATRIX_A = 0x9908B0DF
UPPER, LOWER = 0x80000000, 0x7FFFFFFF


class MT19937:
    def __init__(self, seed: int):
        self.mt = [0] * N_MT
        self.mt[0] = seed & 0xFFFFFFFF
        for i in range(1, N_MT):
            self.mt[i] = (1812433253 * (self.mt[i - 1]
                                        ^ (self.mt[i - 1] >> 30))
                          + i) & 0xFFFFFFFF
        self.index = N_MT

    def _twist(self):
        for i in range(N_MT):
            y = (self.mt[i] & UPPER) | (self.mt[(i + 1) % N_MT] & LOWER)
            self.mt[i] = self.mt[(i + M_MT) % N_MT] ^ (y >> 1)
            if y & 1:
                self.mt[i] ^= MATRIX_A
        self.index = 0

    def extract(self) -> int:
        if self.index >= N_MT:
            self._twist()
        y = self.mt[self.index]
        self.index += 1
        return temper(y)


def temper(y: int) -> int:
    y ^= y >> 11
    y ^= (y << 7) & 0x9D2C5680
    y ^= (y << 15) & 0xEFC60000
    y ^= y >> 18
    return y & 0xFFFFFFFF


def _undo_rshift(y: int, shift: int) -> int:
    x = y
    for _ in range(5):
        x = y ^ (x >> shift)
    return x & 0xFFFFFFFF


def _undo_lshift_mask(y: int, shift: int, mask: int) -> int:
    x = y
    for _ in range(5):
        x = y ^ ((x << shift) & mask)
    return x & 0xFFFFFFFF


def untemper(y: int) -> int:
    y = _undo_rshift(y, 18)
    y = _undo_lshift_mask(y, 15, 0xEFC60000)
    y = _undo_lshift_mask(y, 7, 0x9D2C5680)
    y = _undo_rshift(y, 11)
    return y


def clone_from_outputs(outputs) -> MT19937:
    assert len(outputs) == N_MT
    clone = MT19937.__new__(MT19937)
    clone.mt = [untemper(o) for o in outputs]
    clone.index = N_MT
    return clone


def clone_demo(seed: int = 0xC0FFEE, predict: int = 8) -> dict:
    gen = MT19937(seed)
    observed = [gen.extract() for _ in range(N_MT)]
    clone = clone_from_outputs(observed)
    predicted = [clone.extract() for _ in range(predict)]
    actual = [gen.extract() for _ in range(predict)]
    return {"observed": N_MT, "predicted": predict,
            "all_match": predicted == actual}
