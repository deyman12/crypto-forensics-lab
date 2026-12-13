"""TFHE gate bootstrapping: the real refresh, at last.

Round 110's FHE module refreshed a ciphertext by
decrypting it with the secret key and re-encrypting
- a simulation, honestly disclosed. This module
closes that gap: bootstrapping computed
homomorphically, from the bootstrapping key alone,
never touching the secret key.

The construction is TFHE (Chillotti et al. 2016) at
toy parameters: LWE over the torus Z_{2^32} with a
binary secret, a ring of degree N = 128, GGSW
bootstrapping keys, and blind rotation. A bit is
encoded as +2^29 / -2^29. The bootstrapping key
holds, for each secret bit, a GGSW encryption of
that bit; blind rotation evaluates the decryption
function on the test polynomial, and sample
extraction returns a fresh LWE ciphertext of the
result. Two test polynomials are demonstrated: the
identity (a pure refresh) and NAND (a complete
gate - NAND alone builds every circuit).

Two subtleties this implementation got wrong before
it got them right, and they are the reason the
module is written this way:

- Rotation amounts live in Z_{2N}, not Z_N: X^N
  is -1, so an exponent off by N flips the sign of
  the extracted coefficient.
- A GGSW row pair carries the gadget in the mask
  (A-row, body built from the unmodified mask) and
  in the body (B-row); putting it in both bodies
  encrypts the ciphertext's body instead of its
  message.

Toy parameters, toy security: N = 128, LWE
dimension 64, gadget base 2^11 with 3 levels, and
small uniform noise. The noise after a bootstrap
is about 2^19 against a 2^29 signal - a margin of
ten bits, measured, not assumed.
"""
import random

Q = 1 << 32
MASK = Q - 1
N = 128
DIM = 64
BG = 1 << 11
LEVELS = 3
HALF_BG = BG // 2
SIG = 1 << 29


def _mod32(x):
    return x & MASK


def _signed(x):
    x &= MASK
    return x - Q if x >= (1 << 31) else x


def _poly_add(a, b):
    return [(x + y) & MASK for x, y in zip(a, b)]


def _poly_sub(a, b):
    return [(x - y) & MASK for x, y in zip(a, b)]


def _poly_mul(a, b):
    out = [0] * N
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj == 0:
                continue
            k = i + j
            if k < N:
                out[k] = (out[k] + ai * bj) & MASK
            else:
                out[k - N] = (out[k - N] - ai * bj) & MASK
    return out


def _poly_rot(p, k):
    """Multiply by X^k mod X^N + 1. The exponent lives in
    Z_{2N}: rotating by k and by k + N differ by a sign,
    because X^N = -1."""
    r = k % (2 * N)
    neg = r >= N
    if neg:
        r -= N
    if r == 0:
        return [(-v) & MASK for v in p] if neg else list(p)
    out = [0] * N
    for i, v in enumerate(p):
        j = i + r
        if j < N:
            out[j] = v
        else:
            out[j - N] = (-v) & MASK
    if neg:
        out = [(-v) & MASK for v in out]
    return out


def _decompose(poly):
    """Signed base-BG digit decomposition of each
    coefficient, least significant digit first."""
    digits = [[0] * N for _ in range(LEVELS)]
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
    a = [rng.randrange(Q) for _ in range(N)]
    e = [rng.randint(-err, err) for _ in range(N)]
    b = _poly_add(_poly_add(_poly_mul(a, secret), msg_poly),
                  [x & MASK for x in e])
    return (a, b)


def _ggsw_encrypt(rng, secret, bit, err=16):
    """GGSW encryption of a bit: 2*LEVELS RLWE samples.
    Row pair j carries the gadget BG**j in the mask
    (A-row, body from the unmodified mask) and in the
    body (B-row)."""
    rows = []
    for j in range(LEVELS):
        gadget = [0] * N
        gadget[0] = (bit * (BG ** j)) & MASK
        a0 = [rng.randrange(Q) for _ in range(N)]
        a = _poly_add(a0, gadget)
        e = [rng.randint(-err, err) for _ in range(N)]
        b = _poly_add(_poly_mul(a0, secret),
                      [x & MASK for x in e])
        rows.append((a, b))
        a0 = [rng.randrange(Q) for _ in range(N)]
        e = [rng.randint(-err, err) for _ in range(N)]
        b = _poly_add(
            _poly_add(_poly_mul(a0, secret),
                      [x & MASK for x in e]), gadget)
        rows.append((a0, b))
    return rows


def _ext_product(ggsw, rlwe):
    """GGSW (x) RLWE -> RLWE encrypting bit * message."""
    a, b = rlwe
    da = _decompose(a)
    db = _decompose(b)
    out_a = [0] * N
    out_b = [0] * N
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


def lwe_encrypt(rng, secret, bit, err=16):
    a = [rng.randrange(Q) for _ in range(DIM)]
    e = rng.randint(-err, err)
    msg = SIG if bit else -SIG
    b = (sum(x * y for x, y in zip(a, secret)) + msg + e) & MASK
    return (a, b)


def lwe_decrypt(secret, ciphertext):
    a, b = ciphertext
    phase = (b - sum(x * y for x, y in zip(a, secret))) & MASK
    return 1 if _signed(phase) > 0 else 0


def _rot_amount(v):
    return int(round(v * 2 * N / Q)) % (2 * N)


def _make_test_poly(windows, default=-SIG):
    """Test polynomial: every coefficient is `default`
    except the windows (center, radius, value) in 2N
    index units."""
    t = [default & MASK] * N
    for center, radius, value in windows:
        for d in range(-radius, radius + 1):
            t[(center + d) % N] = value & MASK
    return t


def bootstrap(secret, ring_secret, bk, ciphertext, test_poly):
    """Blind rotation + sample extraction. The secret key
    is never used: only the bootstrapping key and the
    ciphertext enter."""
    a, b = ciphertext
    acc = ([0] * N, list(test_poly))
    acc = (_poly_rot(acc[0], -_rot_amount(b)),
           _poly_rot(acc[1], -_rot_amount(b)))
    for i in range(DIM):
        k = _rot_amount(a[i])
        if k == 0:
            continue
        rot_acc = (_poly_rot(acc[0], k), _poly_rot(acc[1], k))
        diff = (_poly_sub(rot_acc[0], acc[0]),
                _poly_sub(rot_acc[1], acc[1]))
        prod = _ext_product(bk[i], diff)
        acc = (_poly_add(acc[0], prod[0]),
               _poly_add(acc[1], prod[1]))
    a_out = [0] * DIM
    a_out[0] = acc[0][0]
    for i in range(1, DIM):
        a_out[i] = (-acc[0][N - i]) & MASK
    return (a_out, acc[1][0])


def tfhe_demo() -> dict:
    rng = random.Random(20261213)
    secret = [rng.randrange(2) for _ in range(DIM)]
    ring_secret = list(secret) + [0] * (N - DIM)
    bk = [_ggsw_encrypt(rng, ring_secret, bit)
          for bit in secret]
    # NAND on +-SIG inputs: sums -2^30, 0, +2^30 land at
    # 2N indices 192, 0, 64.
    t_nand = _make_test_poly([(0, 16, SIG), (64, 16, -SIG)])
    # Identity: inputs +-SIG land at 2N indices 224, 32.
    t_id = _make_test_poly([(32, 16, SIG), (96, 16, SIG)])
    nand = {}
    for m1 in (0, 1):
        for m2 in (0, 1):
            c1 = lwe_encrypt(rng, secret, m1)
            c2 = lwe_encrypt(rng, secret, m2)
            csum = ([(x + y) & MASK for x, y in zip(c1[0], c2[0])],
                    (c1[1] + c2[1]) & MASK)
            out = bootstrap(secret, ring_secret, bk, csum,
                            t_nand)
            nand[f"{m1}{m2}"] = lwe_decrypt(secret, out)
    refresh = {}
    for m in (0, 1):
        c = lwe_encrypt(rng, secret, m)
        out = bootstrap(secret, ring_secret, bk, c, t_id)
        refresh[str(m)] = lwe_decrypt(secret, out)
    # Noise after one bootstrap: decrypt the extracted
    # phase of a refreshed 1 and measure its distance
    # from the ideal +SIG.
    c = lwe_encrypt(rng, secret, 1)
    out = bootstrap(secret, ring_secret, bk, c, t_id)
    a, b = out
    phase = _signed((b - sum(x * y for x, y in zip(a, secret)))
                    & MASK)
    return {
        "nand_truth_table": nand,
        "nand_correct": nand == {"00": 1, "01": 1,
                                 "10": 1, "11": 0},
        "identity_refresh": refresh,
        "identity_correct": refresh == {"0": 0, "1": 1},
        "post_bootstrap_phase": phase,
        "signal": SIG,
        "noise_after_bootstrap": abs(phase - SIG),
        "secret_key_used_in_bootstrap": False,
    }
