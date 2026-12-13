"""BGV and BFV: the second-generation homomorphic encryption
schemes (Brakerski-Gentry-Vaikuntanathan 2012, Fan-Vercauteren
2012), completing the lab's FHE trilogy with TFHE (Round 148)
and CKKS (Round 149).

Both schemes are RLWE over R = Z_q[X]/(X^8 + 1) at toy
parameters, sharing one core: ternary secret, gadget
relinearisation (base 2^8, evaluation key encrypting
B^j * s^2), tensor-product multiplication. They differ in
how the plaintext is scaled, and that one choice decides
everything about noise management:

- BGV: the message sits bare (m) and the noise is scaled by
  the plaintext modulus t. Encryption: c = (a*u + t*e1,
  b*u + t*e0 + m) with b = -(a*s + t*e). Decryption reads
  (c0 + c1*s) mod t. Multiplication is tensor +
  relinearise; the noise then grows, and BGV manages it by
  modulus switching (dividing the whole ciphertext by p,
  which drops the noise by log2(p) bits).
- BFV: the message is scaled by Delta = floor(q/t).
  Encryption: c = (a*u + e1, b*u + Delta*m + e0) with
  b = -(a*s + e). Decryption rounds (c0 + c1*s) * t / q.
  Multiplication is tensor + relinearise + rescale
  (divide by Delta, bringing the scale Delta^2 back to
  Delta). The rescale is done at a lifted modulus
  Q2 = q * Delta so the tensor product (scale Delta^2)
  does not wrap mod q before the division.

Two implementation details that matter, both found by
measuring rather than assuming:

- BGV's evaluation key must carry its noise scaled by t.
  Relinearisation adds digit * evk-noise to the ciphertext;
  if that noise is not a multiple of t it corrupts the
  message mod t. With a plain small-noise evk the
  (5+1)^2 demo decrypts to 8 instead of 4; with the noise
  scaled by t it decrypts to 4.
- BFV's rescale cannot be a plain division at modulus q:
  Delta^2 * m is a multiple of q for the toy parameters,
  so the tensor product wraps and the message is lost
  (the first attempt decrypted (5+1)^2 to 0). Lifting the
  multiplication to Q2 = q * Delta keeps Delta^2 * m below
  the modulus, and the rescale lands back at q exactly.

Limits, disclosed: toy ring degree and plaintext moduli
(BGV t = 16, BFV t = 256); coefficient packing only, no
CRT batching / SIMD slots; the BGV modulus switch is
demonstrated as a noise-reduction measurement, and the
message does not survive the plain division form at toy
scale (the switch scales message and noise together, so
the demo reports the measured noise drop and the scaled
message, and notes that a production chain chooses its
primes so the switch is exact); secret and errors are
ternary/small; one to two multiplications of depth.
"""
import random

N = 8
BASE = 1 << 8

BGV_T = 16
BGV_Q = 1 << 40
BGV_NLIMB = 5  # 5 * 8 = 40 bits covers Q

BFV_T = 256
BFV_Q = 1 << 40
BFV_DELTA = BFV_Q // BFV_T
BFV_Q2 = BFV_Q * BFV_DELTA  # 2^72, lifted modulus for multiply
BFV_NLIMB2 = 9  # 9 * 8 = 72 bits covers Q2


def _pmul(a, b, q):
    out = [0] * N
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            k = i + j
            if k < N:
                out[k] = (out[k] + x * y) % q
            else:
                out[k - N] = (out[k - N] - x * y) % q
    return out


def _padd(a, b, q):
    return [(x + y) % q for x, y in zip(a, b)]


def _center(v, q):
    return v - q if v > q // 2 else v


class BGV:
    def __init__(self, seed=150):
        self.t = BGV_T
        self.q = BGV_Q
        rng = random.Random(seed)
        self.rng = rng
        self.s = [rng.choice((-1, 0, 1)) for _ in range(N)]
        self.a = [rng.randrange(self.q) for _ in range(N)]
        e = [rng.choice((-1, 0, 1)) for _ in range(N)]
        self.b = [(-x) % self.q for x in _padd(
            _pmul(self.a, self.s, self.q),
            [self.t * v for v in e], self.q)]
        # Evaluation key encrypting B^j * s^2, with the
        # encryption noise scaled by t: relinearisation noise
        # must be 0 mod t or it corrupts the message.
        s2 = _pmul(self.s, self.s, self.q)
        self.evk = []
        for j in range(BGV_NLIMB):
            pt = [(BASE ** j) * c for c in s2]
            self.evk.append(self._enc_raw(pt, self.q, self.t))

    def _enc_raw(self, pt, q, tscale=1):
        a = [self.rng.randrange(q) for _ in range(N)]
        e = [self.rng.choice((-1, 0, 1)) * tscale
             for _ in range(N)]
        b = _padd(_padd(pt, e, q),
                  [(-x) % q for x in _pmul(a, self.s, q)], q)
        return (a, b)

    def encrypt(self, m):
        q, t = self.q, self.t
        u = [self.rng.choice((-1, 0, 1)) for _ in range(N)]
        e0 = [self.rng.choice((-1, 0, 1)) for _ in range(N)]
        e1 = [self.rng.choice((-1, 0, 1)) for _ in range(N)]
        c1 = _padd(_pmul(self.a, u, q), [t * v for v in e1], q)
        c0 = _padd(_padd(_pmul(self.b, u, q),
                         [t * v for v in e0], q),
                   [m] + [0] * (N - 1), q)
        return (c1, c0)

    def decrypt(self, ct, q=None):
        q = q or self.q
        a, b = ct
        v = _padd(b, _pmul(a, self.s, q), q)
        return _center(v[0], q) % self.t

    def noise(self, ct, m, q=None):
        """The integer noise e in v = m + t*e (constant term)."""
        q = q or self.q
        a, b = ct
        v = _padd(b, _pmul(a, self.s, q), q)
        return (_center(v[0], q) - m) // self.t

    def add(self, x, y, q=None):
        q = q or self.q
        return (_padd(x[0], y[0], q), _padd(x[1], y[1], q))

    def multiply(self, x, y):
        q = self.q
        a1, b1 = x
        a2, b2 = y
        d0 = _pmul(b1, b2, q)
        d1 = _padd(_pmul(a1, b2, q), _pmul(a2, b1, q), q)
        d2 = _pmul(a1, a2, q)
        c0, c1 = d0[:], d1[:]
        for j in range(BGV_NLIMB):
            limb = [(v // (BASE ** j)) % BASE for v in d2]
            ea, eb = self.evk[j]
            c0 = _padd(c0, _pmul(limb, eb, q), q)
            c1 = _padd(c1, _pmul(limb, ea, q), q)
        return (c1, c0)

    def mod_switch(self, ct, p):
        """Divide the ciphertext by p, dropping the modulus
        to q // p. The switch scales message and noise
        together, so the noise drops by log2(p) bits; the
        message is recovered only up to that same scale at
        toy parameters (see the module docstring)."""
        q2 = self.q // p

        def sw(v):
            return round(_center(v, self.q) / p) % q2

        return ([sw(v) for v in ct[0]],
                [sw(v) for v in ct[1]]), q2


class BFV:
    def __init__(self, seed=150):
        self.t = BFV_T
        self.q = BFV_Q
        self.delta = BFV_DELTA
        self.q2 = BFV_Q2
        rng = random.Random(seed)
        self.rng = rng
        self.s = [rng.choice((-1, 0, 1)) for _ in range(N)]
        self.a = [rng.randrange(self.q) for _ in range(N)]
        e = [rng.choice((-1, 0, 1)) for _ in range(N)]
        self.b = [(-x) % self.q for x in _padd(
            _pmul(self.a, self.s, self.q), e, self.q)]
        # Evaluation key at the lifted modulus Q2.
        s2 = _pmul(self.s, self.s, self.q2)
        self.evk2 = []
        for j in range(BFV_NLIMB2):
            pt = [(BASE ** j) * c for c in s2]
            self.evk2.append(self._enc_raw(pt, self.q2))

    def _enc_raw(self, pt, q):
        a = [self.rng.randrange(q) for _ in range(N)]
        e = [self.rng.choice((-1, 0, 1)) for _ in range(N)]
        b = _padd(_padd(pt, e, q),
                  [(-x) % q for x in _pmul(a, self.s, q)], q)
        return (a, b)

    def encrypt(self, m):
        q = self.q
        u = [self.rng.choice((-1, 0, 1)) for _ in range(N)]
        e0 = [self.rng.choice((-1, 0, 1)) for _ in range(N)]
        e1 = [self.rng.choice((-1, 0, 1)) for _ in range(N)]
        c1 = _padd(_pmul(self.a, u, q), e1, q)
        c0 = _padd(_padd(_pmul(self.b, u, q), e0, q),
                   [self.delta * m] + [0] * (N - 1), q)
        return (c1, c0)

    def decrypt(self, ct, q=None):
        q = q or self.q
        a, b = ct
        v = _padd(b, _pmul(a, self.s, q), q)
        return round(_center(v[0], q) * self.t / q) % self.t

    def noise(self, ct, m, q=None):
        """The integer noise e in v = Delta*m + e."""
        q = q or self.q
        a, b = ct
        v = _padd(b, _pmul(a, self.s, q), q)
        return _center(v[0], q) - self.delta * m

    def add(self, x, y, q=None):
        q = q or self.q
        return (_padd(x[0], y[0], q), _padd(x[1], y[1], q))

    def multiply(self, x, y):
        q2, delta = self.q2, self.delta
        a1, b1 = x
        a2, b2 = y
        # Lift to Q2: the components are < q < Q2, so the
        # RLWE relation holds over the integers and the
        # tensor product (scale Delta^2) does not wrap.
        d0 = _pmul(b1, b2, q2)
        d1 = _padd(_pmul(a1, b2, q2), _pmul(a2, b1, q2), q2)
        d2 = _pmul(a1, a2, q2)
        c0, c1 = d0[:], d1[:]
        for j in range(BFV_NLIMB2):
            limb = [(v // (BASE ** j)) % BASE for v in d2]
            ea, eb = self.evk2[j]
            c0 = _padd(c0, _pmul(limb, eb, q2), q2)
            c1 = _padd(c1, _pmul(limb, ea, q2), q2)
        # Rescale by Delta: scale Delta^2 -> Delta, modulus
        # Q2 -> Q2 / Delta = q.
        def rs(v):
            return round(_center(v, q2) / delta) % self.q

        return ([rs(v) for v in c1], [rs(v) for v in c0])


def bgv_bfv_demo() -> dict:
    bgv = BGV(seed=150)
    m = 5
    ct = bgv.encrypt(m)
    dec = bgv.decrypt(ct)
    one = bgv.encrypt(1)
    xp1 = bgv.add(ct, one)
    sq = bgv.multiply(xp1, xp1)
    sq_val = bgv.decrypt(sq)
    sq_noise = bgv.noise(sq, 36)
    # Depth two: ((m+1)^2 + 1)^2 = 37^2 = 1369 = 9 mod 16.
    sq2 = bgv.multiply(bgv.add(sq, one), bgv.add(sq, one))
    sq2_val = bgv.decrypt(sq2)
    sq2_noise = bgv.noise(sq2, 1369)
    # Modulus switch on the depth-two ciphertext: the noise
    # should drop by log2(1024) = 10 bits. The message is
    # scaled by the same factor, so it is measured against
    # the scaled expectation, not the original message.
    p = 1 << 10
    sw, q2 = bgv.mod_switch(sq2, p)
    a, b = sw
    v = _padd(b, _pmul(a, bgv.s, q2), q2)
    scaled = round(1369 / p)
    sw_noise = _center(v[0], q2) - scaled * bgv.t
    # (noise is reported in units of t: sw_noise / t)
    bgv_out = {
        "decrypt_encrypt": dec,
        "decrypt_correct": dec == m,
        "square": sq_val,
        "square_correct": sq_val == 4,
        "square_noise_bits": abs(sq_noise).bit_length(),
        "depth2": sq2_val,
        "depth2_correct": sq2_val == 9,
        "depth2_noise_bits": abs(sq2_noise).bit_length(),
        "switch_noise_bits_before": abs(sq2_noise).bit_length(),
        "switch_noise_bits_after": abs(sw_noise // bgv.t).bit_length(),
        "switch_dropped_bits": (abs(sq2_noise).bit_length()
                                - abs(sw_noise // bgv.t).bit_length()),
        "switch_factor_log2": 10,
    }

    bfv = BFV(seed=150)
    ct = bfv.encrypt(m)
    dec = bfv.decrypt(ct)
    add = bfv.add(ct, bfv.encrypt(3))
    add_val = bfv.decrypt(add)
    one = bfv.encrypt(1)
    xp1 = bfv.add(ct, one)
    sq = bfv.multiply(xp1, xp1)
    sq_val = bfv.decrypt(sq)
    sq_noise = bfv.noise(sq, 36)
    sq2 = bfv.multiply(bfv.add(sq, one), bfv.add(sq, one))
    sq2_val = bfv.decrypt(sq2)
    sq2_noise = bfv.noise(sq2, 89)
    bfv_out = {
        "decrypt_encrypt": dec,
        "decrypt_correct": dec == m,
        "add_5_3": add_val,
        "add_correct": add_val == 8,
        "square": sq_val,
        "square_correct": sq_val == 36,
        "square_noise_bits": abs(sq_noise).bit_length(),
        "depth2": sq2_val,
        "depth2_correct": sq2_val == 89,
        "depth2_noise_bits": abs(sq2_noise).bit_length(),
        "delta_bits": BFV_DELTA.bit_length() - 1,
    }
    return {"bgv": bgv_out, "bfv": bfv_out}
