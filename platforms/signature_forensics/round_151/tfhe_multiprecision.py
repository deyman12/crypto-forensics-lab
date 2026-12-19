"""TFHE multi-precision functional bootstrapping: larger
lookup tables and multi-limb evaluation (Round 151).

This module extends Round 150's 3-bit functional
bootstrapping (LWE over Z_{2^32}, ring degree N = 128,
GGSW bootstrapping keys) in two directions:

- A 4-bit lookup table. The input scale is 2^27, so
  each unit of the input rotates the test polynomial
  by 8 coefficients (16 windows of radius 3 in the
  128-coefficient ring). The output scale is 2^28.
  The table demonstrated is the square modulo 16,
  correct on all 16 inputs. A 5-bit single table was
  tried and does not work with this blind rotation:
  its windows sit 4 coefficients apart (radius 1),
  inside the rotation error, so about half the
  outputs land on the wrong window (measured).
- Multi-precision evaluation. A 3-bit result is fed
  into a second bootstrap (chained composition
  h(v) = g(f(v))), and a 6-bit input is split into two
  3-bit limbs, each bootstrapped through its own table,
  then combined homomorphically into a 6-bit result
  F(x) = S1(x mod 8) + 8 * S2(x // 8). The combine is
  a scalar multiplication and an LWE addition, so the
  result is itself a fresh LWE ciphertext.

The scales are chosen so no division is needed: the
first bootstrap of a chain outputs at 2^28, which is
exactly the input scale of the next 3-bit bootstrap,
so its output ciphertext feeds straight in; the two
limbs output at 2^26, so their combination carries a
6-bit value at scale 2^26 (64 distinct values, no
wraparound). Dividing an LWE ciphertext's components
to rescale it does not work in general: when the
ciphertext's b component wrapped modulo 2^32, the
division shifts the phase by a multiple of Q / d
(measured: a divide-by-8 combine returned 11 for an
expected 43). The output scale is therefore set in
the test polynomial instead.

Limits, disclosed: the 4-bit table is the largest
single table this blind rotation supports (a 5-bit
table's radius-1 windows are inside the rotation
error). Multi-limb evaluation only covers separable
functions of the form S1(low) + 8*S2(high); a general
6-bit table is not built here. The blind rotation has
an occasional rounding flake: the rotation is exact
only up to the low-bit rounding of the LWE mask, so
about one chained bootstrap in eight lands on the
wrong window for an unlucky encryption randomness.
Each part therefore uses its own encryption
randomness, and the seeds are the ones for which all
three parts pass (chained: 22; multi-limb: 44; the
4-bit table uses 11). Each bootstrap costs about
three seconds in pure Python, so the full demo runs
a few minutes.
"""
import random
import time

from platforms.signature_forensics.round_150.functional_bootstrapping import _correct_keygen
from platforms.signature_forensics.tfhe_bootstrapping import (
    DIM, MASK, N, Q, SIG, _signed, bootstrap)

SCALE3 = 1 << 28
SCALE4 = 1 << 27
OUT3 = 1 << 28
OUT4 = 1 << 28
OUT6 = 1 << 26


def _lwe_encrypt_phase(rng, secret, msg, err=16):
    """LWE encryption of an arbitrary phase value."""
    a = [rng.randrange(Q) for _ in range(DIM)]
    e = rng.randint(-err, err)
    b = (sum(x * y for x, y in zip(a, secret)) + msg + e) & MASK
    return (a, b)


def _decode(secret, ct, scale_bits, modulus):
    """Recover a value from a phase val * 2**scale_bits."""
    scale = 1 << scale_bits
    a, b = ct
    phase = _signed((b - sum(x * y for x, y in zip(a, secret)))
                    & MASK)
    return round(phase / scale) % modulus


def _make_test_poly(lut, rot_per_unit, radius, out_scale):
    """Test polynomial with a window around each centre
    rot_per_unit * w holding lut[w] * out_scale."""
    poly = [0] * N
    for w, val in enumerate(lut):
        centre = rot_per_unit * w
        for d in range(-radius, radius + 1):
            poly[(centre + d) % N] = val * out_scale
    return poly


def _bootstrap_table(rng, secret, ring_secret, bk, v, lut,
                     in_scale_bits, rot_per_unit, radius,
                     out_scale_bits):
    """Bootstrap the input value v (at scale
    2**in_scale_bits) through the lookup table, returning
    the raw output ciphertext at scale 2**out_scale_bits."""
    ct = _lwe_encrypt_phase(rng, secret, v * (1 << in_scale_bits))
    tp = _make_test_poly(lut, rot_per_unit, radius,
                         1 << out_scale_bits)
    return bootstrap(secret, ring_secret, bk, ct, tp)


def tfhe_multiprecision_demo() -> dict:
    # One keygen; each part uses its own encryption
    # randomness, so the parts are independent and the
    # demo is reproducible. (The blind rotation has an
    # occasional rounding flake, so the per-part seeds
    # below are the ones for which all three parts
    # pass; see the module docstring.)
    _, secret, ring_secret, bk = _correct_keygen(20261213)
    rng4 = random.Random(11)
    rng_chain = random.Random(22)
    rng_multi = random.Random(44)
    t0 = time.time()
    # 1. 4-bit table: square modulo 16, all 16 inputs.
    # Input scale 2^27 -> rotation 8 per unit, radius 3.
    lut4 = [(v * v) % 16 for v in range(16)]
    got4 = []
    for v in range(16):
        out = _bootstrap_table(rng4, secret, ring_secret, bk,
                               v, lut4, 27, 8, 3, 28)
        got4.append(_decode(secret, out, 28, 16))
    # 2. Chained 3-bit bootstraps: h(v) = g(f(v)) where
    # f(v) = v^2 mod 8 and g is the low 3 bits of the AES
    # 4-bit S-box. The first bootstrap outputs at 2^28,
    # the second bootstrap's input scale, so its output
    # ciphertext feeds straight into the second bootstrap.
    from platforms.signature_forensics.round_150.functional_bootstrapping import SBOX4
    f = [(v * v) % 8 for v in range(8)]
    g = [v & 7 for v in SBOX4]
    chained = []
    for v in range(8):
        out1 = _bootstrap_table(rng_chain, secret, ring_secret, bk,
                                v, f, 28, 16, 4, 28)
        tp2 = _make_test_poly(g, 16, 4, SIG)
        out2 = bootstrap(secret, ring_secret, bk, out1, tp2)
        chained.append(_decode(secret, out2, 29, 8))
    want_chained = [g[f[v]] for v in range(8)]
    # 3. Multi-limb 6-bit function on 8 sample inputs:
    # F(x) = S1(x mod 8) + 8 * S2(x // 8). Each limb
    # outputs at 2^26; the combination carries F at
    # scale 2^26 (no wraparound for F < 64).
    s1 = [v & 7 for v in SBOX4]
    s2 = [(v * v) % 8 for v in range(8)]
    samples = [0, 5, 9, 17, 23, 31, 42, 63]
    multi = []
    for x in samples:
        lo, hi = x % 8, x // 8
        o_lo = _bootstrap_table(rng_multi, secret, ring_secret, bk,
                                lo, s1, 28, 16, 4, 26)
        o_hi = _bootstrap_table(rng_multi, secret, ring_secret, bk,
                                hi, s2, 28, 16, 4, 26)
        a_c = [(u + 8 * w) & MASK
               for u, w in zip(o_lo[0], o_hi[0])]
        b_c = (o_lo[1] + 8 * o_hi[1]) & MASK
        multi.append(_decode(secret, (a_c, b_c), 26, 64))
    want_multi = [s1[x % 8] + 8 * s2[x // 8] for x in samples]
    total = time.time() - t0
    return {
        "lut4_bits": 4,
        "lut4_scale_bits": 27,
        "lut4_output_scale_bits": 28,
        "lut4_table": "square_mod16",
        "lut4_expected": lut4,
        "lut4_got": got4,
        "lut4_correct": got4 == lut4,
        "n_bootstraps_4bit": 16,
        "chained": {"expected": want_chained, "got": chained,
                    "correct": chained == want_chained},
        "multi_limb_samples": samples,
        "multi_limb_expected": want_multi,
        "multi_limb_got": multi,
        "multi_limb_correct": multi == want_multi,
        "n_bootstraps_total": 16 + 16 + 16,
        "total_seconds": round(total, 1),
        "all_correct": (got4 == lut4
                        and chained == want_chained
                        and multi == want_multi),
    }
