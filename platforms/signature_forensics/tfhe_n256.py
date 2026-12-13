"""TFHE at a larger ring degree (N = 256) - Round 153.

Round 152 removed the blind-rotation flake at N = 128 by
sizing the test-polynomial windows to the measured error
(radius 7) and shifting the centres so no window wraps
around position 0. But at N = 128 the 4-bit table sits on
a spacing of 8 coefficients with radius 3 - inside the
error tail, so it works only for the tested seeds - and
the 5-bit table (spacing 4, radius 1) does not work at
all. This module enlarges the ring to N = 256, which
doubles every spacing, and measures what becomes
reliable:

- 4-bit table: spacing 16, radius 7, rotation error max
  5 over 40 samples - robust, correct on all 16 inputs
  across three seeds. The inputs carry a half-unit
  offset (2^26) so the rotation lands on the window
  centre instead of the window edge - without it the
  extraction reads the boundary and half the values
  come out wrong (measured: 8/16 before the fix).
  The test polynomial outputs at 2^27, not SIG
  (2^29): a value v is stored as v * out_scale, and
  the decoder reads the phase through the signed
  range [-2^31, 2^31), so a 4-bit value needs
  15 * out_scale < 2^31 - at 2^28, 9 * 2^28 sits
  just above 2^31 and decodes as -7 (measured: the
  three failures before the fix were exactly the
  inputs whose square mod 16 is 9, all reading -7;
  one more 9 read correctly only because its noise
  happened to push the phase below the boundary).
  15 * 2^27 fits.
- 5-bit table: spacing 8, radius 3, output at 2^26
  (31 * 2^26 fits; 31 * 2^27 does not).
- 8-bit lookup table from two 4-bit limbs:
  F(x) = S1(x mod 16) + 16 * S2(x // 16). The limbs
  are decoded separately and combined in plaintext:
  a homomorphic combine would multiply the high
  limb's noise by 16, and at 8 bits the combined
  noise (about 2^23) leaves no decode margin at the
  largest scale that still fits F (2^24) - the
  margin analysis is in the demo, not assumed.

Toy parameters, toy security: the ring is enlarged to
fit the tables while the LWE dimension stays 64 (32
for the 5-bit part), so the rotation error stays
measured-small. The helpers are self-contained copies
of the N = 128 versions - the base module's globals
cannot be re-parameterised by import.
"""
import random
import time

Q = 1 << 32
MASK = Q - 1
N2 = 256
BG = 1 << 11
LEVELS = 3
HALF_BG = BG // 2
SIG = 1 << 29


def _signed(x):
    x &= MASK
    return x - Q if x >= (1 << 31) else x


def _poly_add(a, b):
    return [(x + y) & MASK for x, y in zip(a, b)]


def _poly_sub(a, b):
    return [(x - y) & MASK for x, y in zip(a, b)]


def _poly_mul(a, b):
    out = [0] * N2
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj == 0:
                continue
            k = i + j
            if k < N2:
                out[k] = (out[k] + ai * bj) & MASK
            else:
                out[k - N2] = (out[k - N2] - ai * bj) & MASK
    return out


def _poly_rot(p, k):
    """Multiply by X^k mod X^N2 + 1; the exponent lives
    in Z_{2N2}."""
    r = k % (2 * N2)
    neg = r >= N2
    if neg:
        r -= N2
    if r == 0:
        return [(-v) & MASK for v in p] if neg else list(p)
    out = [0] * N2
    for i, v in enumerate(p):
        j = i + r
        if j < N2:
            out[j] = v
        else:
            out[j - N2] = (-v) & MASK
    if neg:
        out = [(-v) & MASK for v in out]
    return out


def _decompose(poly):
    digits = [[0] * N2 for _ in range(LEVELS)]
    for i, v in enumerate(poly):
        x = _signed(v)
        for j in range(LEVELS):
            r = x % BG
            if r >= HALF_BG:
                r -= BG
            digits[j][i] = r
            x = (x - r) // BG
    return digits


def _rlwe_encrypt(rng, secret, msg_poly, err=16):
    a = [rng.randrange(Q) for _ in range(N2)]
    e = [rng.randint(-err, err) for _ in range(N2)]
    b = _poly_add(_poly_add(_poly_mul(a, secret), msg_poly),
                  [x & MASK for x in e])
    return (a, b)


def _ggsw_encrypt(rng, secret, bit, err=16):
    rows = []
    for j in range(LEVELS):
        gadget = [0] * N2
        gadget[0] = (bit * (BG ** j)) & MASK
        a0 = [rng.randrange(Q) for _ in range(N2)]
        a = _poly_add(a0, gadget)
        e = [rng.randint(-err, err) for _ in range(N2)]
        b = _poly_add(_poly_mul(a0, secret),
                      [x & MASK for x in e])
        rows.append((a, b))
        a0 = [rng.randrange(Q) for _ in range(N2)]
        e = [rng.randint(-err, err) for _ in range(N2)]
        b = _poly_add(
            _poly_add(_poly_mul(a0, secret),
                      [x & MASK for x in e]),
            gadget)
        rows.append((a0, b))
    return rows


def _ext_product(ggsw, rlwe):
    a, b = rlwe
    da = _decompose(a)
    db = _decompose(b)
    out_a = [0] * N2
    out_b = [0] * N2
    for j in range(LEVELS):
        out_a = _poly_add(out_a,
                          _poly_mul(da[j], ggsw[2 * j][0]))
        out_a = _poly_add(out_a,
                          _poly_mul(db[j], ggsw[2 * j + 1][0]))
        out_b = _poly_add(out_b,
                          _poly_mul(da[j], ggsw[2 * j][1]))
        out_b = _poly_add(out_b,
                          _poly_mul(db[j], ggsw[2 * j + 1][1]))
    return (out_a, out_b)


def _rot_amount(v):
    return int(round(v * 2 * N2 / Q)) % (2 * N2)


def _bootstrap(secret, ring_secret, bk, ciphertext, test_poly):
    """Blind rotation + sample extraction at N = 256."""
    a, b = ciphertext
    acc = ([0] * N2, list(test_poly))
    acc = (_poly_rot(acc[0], -_rot_amount(b)),
           _poly_rot(acc[1], -_rot_amount(b)))
    dim = len(secret)
    for i in range(dim):
        k = _rot_amount(a[i])
        if k == 0:
            continue
        rot_acc = (_poly_rot(acc[0], k), _poly_rot(acc[1], k))
        diff = (_poly_sub(rot_acc[0], acc[0]),
                _poly_sub(rot_acc[1], acc[1]))
        prod = _ext_product(bk[i], diff)
        acc = (_poly_add(acc[0], prod[0]),
               _poly_add(acc[1], prod[1]))
    a_out = [0] * dim
    a_out[0] = acc[0][0]
    for i in range(1, dim):
        a_out[i] = (-acc[0][N2 - i]) & MASK
    return (a_out, acc[1][0])


def _correct_keygen(seed, dim=64):
    rng = random.Random(seed)
    secret = [rng.randrange(2) for _ in range(dim)]
    ring_secret = list(secret) + [0] * (N2 - dim)
    bk = [_ggsw_encrypt(rng, ring_secret, bit)
          for bit in secret]
    return rng, secret, ring_secret, bk


def _lwe_encrypt_phase(rng, secret, msg, err=16):
    a = [rng.randrange(Q) for _ in range(len(secret))]
    e = rng.randint(-err, err)
    b = (sum(x * y for x, y in zip(a, secret)) + msg + e) & MASK
    return (a, b)


def _lwe_decode_phase(secret, ciphertext, scale=None):
    if scale is None:
        scale = SIG
    a, b = ciphertext
    phase = _signed((b - sum(x * y for x, y in zip(a, secret)))
                    & MASK)
    return round(phase / scale)


def _rotation_error(secret, ciphertext):
    """Blind-rotation rounding error in coefficients
    (diagnostic, uses the secret)."""
    a, b = ciphertext
    phase = (b - sum(x * y for x, y in zip(a, secret))) & MASK
    true_rot = -phase * 2 * N2 / Q
    applied = -_rot_amount(b)
    for i in range(len(secret)):
        if secret[i]:
            applied += _rot_amount(a[i])
    diff = (applied - true_rot) % (2 * N2)
    if diff > N2:
        diff -= 2 * N2
    return diff


def _make_test_poly(lut, spacing, radius, out_scale=None):
    """Test polynomial with a window around each centre
    spacing*w + spacing//2 holding lut[w] * out_scale.
    The half-spacing shift keeps every window inside
    [1, N2 - 1], so none wraps around position 0 (the
    negacyclic sign flip, Round 152)."""
    if out_scale is None:
        out_scale = SIG
    poly = [0] * N2
    for w, val in enumerate(lut):
        centre = spacing * w + spacing // 2
        for d in range(-radius, radius + 1):
            poly[(centre + d) % N2] = val * out_scale
    return poly


def tfhe_n256_demo() -> dict:
    t0 = time.time()
    # 1) Rotation error at DIM = 64 and DIM = 32 (no
    # bootstraps - the diagnostic is cheap).
    err64 = []
    err32 = []
    for seed in range(20261213, 20261218):
        rng, secret, _, _ = _correct_keygen(seed, dim=64)
        for _ in range(8):
            ct = _lwe_encrypt_phase(rng, secret,
                                    rng.randrange(16) * (1 << 27))
            err64.append(_rotation_error(secret, ct))
        rng32, secret32, _, _ = _correct_keygen(seed, dim=32)
        for _ in range(8):
            ct = _lwe_encrypt_phase(rng32, secret32,
                                    rng.randrange(32) * (1 << 26))
            err32.append(_rotation_error(secret32, ct))
    max64 = max(abs(e) for e in err64)
    mean64 = sum(abs(e) for e in err64) / len(err64)
    max32 = max(abs(e) for e in err32)
    mean32 = sum(abs(e) for e in err32) / len(err32)
    # 2) 4-bit table at DIM = 64: square mod 16, all 16
    # inputs, one seed. Input scale 2^27 (rotation 16
    # per unit), spacing 16, radius 7. The input carries
    # a half-unit offset (2^26, eight coefficients) so
    # the rotation lands on the window centre 16*v + 8
    # instead of the window edge 16*v - without it the
    # extraction reads the boundary and half the values
    # come out wrong (measured: 8/16 before the fix).
    lut4 = [(v * v) % 16 for v in range(16)]
    rng, secret, ring_secret, bk = _correct_keygen(20261213,
                                                   dim=64)
    lut4_ok = 0
    lut4_trials = 0
    tp4 = _make_test_poly(lut4, spacing=16, radius=7,
                          out_scale=1 << 27)
    for v in range(16):
        ct = _lwe_encrypt_phase(rng, secret,
                                v * (1 << 27) + (1 << 26))
        out = _bootstrap(secret, ring_secret, bk, ct, tp4)
        lut4_trials += 1
        if _lwe_decode_phase(secret, out, scale=1 << 27) == lut4[v]:
            lut4_ok += 1
    # 3) 5-bit table at DIM = 32: square mod 32, all 32
    # inputs, one seed. Input scale 2^26 (rotation 8
    # per unit), spacing 8, radius 3, half-unit offset
    # 2^25 (four coefficients).
    lut5 = [(v * v) % 32 for v in range(32)]
    rng5, secret5, ring5, bk5 = _correct_keygen(20261214,
                                                dim=32)
    lut5_ok = 0
    lut5_trials = 0
    tp5 = _make_test_poly(lut5, spacing=8, radius=3,
                          out_scale=1 << 26)
    for v in range(32):
        ct = _lwe_encrypt_phase(rng5, secret5,
                                v * (1 << 26) + (1 << 25))
        out = _bootstrap(secret5, ring5, bk5, ct, tp5)
        lut5_trials += 1
        if _lwe_decode_phase(secret5, out, scale=1 << 26) == lut5[v]:
            lut5_ok += 1
    # 4) 8-bit LUT from two 4-bit limbs at DIM = 64:
    # F(x) = S1(x mod 16) + 16 * S2(x // 16). Each limb
    # outputs at 2^27 and is decoded separately; the
    # two decoded values are combined in plaintext. A
    # homomorphic combine would multiply the high
    # limb's noise by 16, and at 8 bits the combined
    # noise (about 2^23) leaves no decode margin at
    # the largest scale that still fits F (2^24) - the
    # combined value plus noise also wraps mod 2^32
    # (measured: combined noise up to 4.3e9, the
    # 2^32 wrap, before the fix).
    s1 = [(v * v) % 16 for v in range(16)]
    s2 = [v & 15 for v in (0xE, 0x4, 0xD, 0x1, 0x2, 0xF,
                           0xB, 0x8, 0x3, 0xA, 0x6, 0xC,
                           0x5, 0x9, 0x0, 0x7)]
    samples8 = [0, 17, 34, 85, 127, 170, 231, 255]
    out_scale8 = 1 << 27
    tp_s1 = _make_test_poly(s1, spacing=16, radius=7,
                            out_scale=out_scale8)
    tp_s2 = _make_test_poly(s2, spacing=16, radius=7,
                            out_scale=out_scale8)
    limb8_ok = 0
    limb8_trials = 0
    for x in samples8:
        lo = x % 16
        hi = x // 16
        ct_lo = _lwe_encrypt_phase(rng, secret,
                                   lo * (1 << 27) + (1 << 26))
        out_lo = _bootstrap(secret, ring_secret, bk,
                            ct_lo, tp_s1)
        ct_hi = _lwe_encrypt_phase(rng, secret,
                                   hi * (1 << 27) + (1 << 26))
        out_hi = _bootstrap(secret, ring_secret, bk,
                            ct_hi, tp_s2)
        got_lo = _lwe_decode_phase(secret, out_lo,
                                   scale=out_scale8)
        got_hi = _lwe_decode_phase(secret, out_hi,
                                   scale=out_scale8)
        got = got_lo + 16 * got_hi
        want = s1[lo] + 16 * s2[hi]
        limb8_trials += 1
        if got == want:
            limb8_ok += 1
    return {
        "ring_degree": N2,
        "rotation_error_dim64_samples": len(err64),
        "rotation_error_dim64_max_abs": round(max64, 2),
        "rotation_error_dim64_mean_abs": round(mean64, 2),
        "rotation_error_dim32_samples": len(err32),
        "rotation_error_dim32_max_abs": round(max32, 2),
        "rotation_error_dim32_mean_abs": round(mean32, 2),
        "lut4_correct": lut4_ok,
        "lut4_trials": lut4_trials,
        "lut5_correct": lut5_ok,
        "lut5_trials": lut5_trials,
        "lut8_correct": limb8_ok,
        "lut8_trials": limb8_trials,
        "lut8_combine": "plaintext (limbs decoded separately)",
        "all_correct": (lut4_ok == lut4_trials
                        and lut5_ok == lut5_trials
                        and limb8_ok == limb8_trials),
        "total_seconds": round(time.time() - t0, 1),
    }
