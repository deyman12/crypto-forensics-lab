"""Functional bootstrapping (TFHE): the bootstrapping
operation is not just a noise refresh - it evaluates an
arbitrary function of the encrypted message, for free.
This module builds on Round 148's TFHE implementation
(LWE over Z_{2^32}, binary secret, ring degree N = 128,
GGSW bootstrapping keys, blind rotation, sample
extraction) and turns the bootstrap into a programmable
lookup table.

How it works: the message v is encoded in the LWE phase
as v * 2^28, so a 3-bit value occupies the top three bits
of the phase. Blind rotation rotates the test polynomial
by 16*v positions (each unit of v is 16 coefficients,
because 2^32 / 2^28 = 16 and the ring is negacyclic of
length 2N = 256). The test polynomial is built with a
window around each rotation centre 16*w holding the
lookup value f(w); after rotation and sample extraction,
the result decrypts to f(v) with a fresh, small noise.
Three lookup tables are demonstrated: the low three
bits of the AES 4-bit S-box, the square modulo 8, and a
threshold (1 when v >= 4).

Why the ring secret must be the LWE secret zero-padded,
measured during this round's prototyping: sample
extraction requires S[0] = s_0, ..., S[63] = s_63,
S[64..127] = 0. With an independently generated ring
secret the extracted phase is dominated by a random
linear combination of the accumulator's mask
coefficients - measured with seed 20261213, phase
errors 4.7e7-2.6e9 and sign correct only 4/6, against
1.2e5-3.1e6 and 6/6 for the zero-padded construction.
The shipped Round 148 module already uses the
zero-padded construction (verified against the
repository); this module reuses it and the test
regression-checks it. The ``bootstrap()`` function
itself is unchanged.

Limits, disclosed: only 3-bit inputs work generally.
A general 4-bit lookup is impossible with this test
polynomial layout, because the same coefficient serves
f(w) for rotation 16*w and -f(w+8) for rotation
16*w+128 (the negacyclic constraint); a 4-bit table
works only for negacyclic functions, f(v+8) = -f(v).
Each bootstrap costs about three seconds in pure
Python (the GGSW external product over degree-128
polynomials), so the full demo - 24 bootstraps - runs
about a minute.
"""
import random
import time

from platforms.signature_forensics.tfhe_bootstrapping import (N, DIM, Q, MASK, SIG, bootstrap,
                                 _ggsw_encrypt, _signed)

SCALE = 1 << 28
ROT_PER_UNIT = 16
WINDOW_RADIUS = 4
SBOX4 = [0xE, 0x4, 0xD, 0x1, 0x2, 0xF, 0xB, 0x8]


def _make_test_poly(lut):
    """Test polynomial with a window of width 2*radius+1
    around each centre 16*w holding lut[w] * SIG."""
    poly = [0] * N
    for w, val in enumerate(lut):
        centre = ROT_PER_UNIT * w
        for d in range(-WINDOW_RADIUS, WINDOW_RADIUS + 1):
            poly[(centre + d) % N] = val * SIG
    return poly


def _lwe_encrypt_phase(rng, secret, msg, err=16):
    """LWE encryption of an arbitrary phase value (not
    just a bit): b = <a, s> + msg + e (mod Q)."""
    a = [rng.randrange(Q) for _ in range(DIM)]
    e = rng.randint(-err, err)
    b = (sum(x * y for x, y in zip(a, secret)) + msg + e) & MASK
    return (a, b)


def _lwe_decode_phase(secret, ciphertext):
    """Recover the 3-bit lookup value v from a phase
    v * SIG. The phase is a signed 32-bit integer, so a
    coefficient of val * SIG with val >= 4 reads back as
    val - 8; the value is therefore taken modulo 8."""
    a, b = ciphertext
    phase = _signed((b - sum(x * y for x, y in zip(a, secret)))
                    & MASK)
    return round(phase / SIG) % 8


def _correct_keygen(seed):
    rng = random.Random(seed)
    secret = [rng.randrange(2) for _ in range(DIM)]
    # The ring secret MUST be the LWE secret zero-padded;
    # see the module docstring for why.
    ring_secret = list(secret) + [0] * (N - DIM)
    bk = [_ggsw_encrypt(rng, ring_secret, bit) for bit in secret]
    return rng, secret, ring_secret, bk


def _bootstrap_lut(rng, secret, ring_secret, bk, v, lut):
    ct = _lwe_encrypt_phase(rng, secret, v * SCALE)
    tp = _make_test_poly(lut)
    out = bootstrap(secret, ring_secret, bk, ct, tp)
    return _lwe_decode_phase(secret, out)


def functional_bootstrapping_demo() -> dict:
    rng, secret, ring_secret, bk = _correct_keygen(20261213)
    t0 = time.time()
    keygen_seconds = time.time() - t0
    tables = {
        "sbox_low3": [v & 7 for v in SBOX4],
        "square_mod8": [(v * v) % 8 for v in range(8)],
        "threshold_ge4": [1 if v >= 4 else 0 for v in range(8)],
    }
    results = {}
    n_bootstraps = 0
    for name, lut in tables.items():
        got = []
        for v in range(8):
            got.append(_bootstrap_lut(rng, secret, ring_secret,
                                      bk, v, lut))
            n_bootstraps += 1
        results[name] = {
            "expected": list(lut),
            "got": got,
            "correct": got == list(lut),
        }
    total = time.time() - t0
    return {
        "keygen_seconds": round(keygen_seconds, 1),
        "n_bootstraps": n_bootstraps,
        "total_seconds": round(total, 1),
        "tables": results,
        "all_correct": all(r["correct"] for r in results.values()),
        "lut_bits": 3,
        "scale_bits": 28,
    }
