"""CKKS: homomorphic encryption for approximate arithmetic
over real numbers (Cheon-Kim-Kim-Song 2017).

A teaching implementation at toy parameters: ring degree
N = 8 (four real slots), modulus chain q0 = 2^60 -> q1
= 2^40, scale Delta = 2^20. It implements the full
CKKS pipeline honestly: canonical-embedding encode
(solve the 8x8 real Vandermonde system at the primitive
16th roots of unity), RLWE encrypt, add, multiply with
gadget-decomposition relinearisation (base 2^8, evaluation
key encrypting B^j * s^2), and rescale. No step is
simulated: the demo encrypts [1.5, 2.5, -0.5, 3.0],
computes (x + 1)^2 homomorphically, decrypts, and
reports the per-slot error against the exact values.

Limits, disclosed: toy ring degree and a single
multiplication depth; the secret is ternary; the
evaluation key is at the same modulus (real CKKS uses
a larger special modulus); noise is tracked only
through the measured decryption error.
"""
import cmath
import math
import random

N = 8
NSLOT = 4
DELTA = 1 << 20
Q0 = 1 << 60
Q1 = 1 << 40
BASE = 1 << 8
NLIMB = 8


def _roots():
    return [cmath.exp(2j * math.pi * (2 * j + 1) / 16)
            for j in range(NSLOT)]


def _solve(A, b):
    """Real Gaussian elimination (small dense system)."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col] / pv
                for k in range(col, n + 1):
                    M[r][k] -= f * M[col][k]
    return [M[i][n] / M[i][i] for i in range(n)]


def encode(vec):
    """Real vector of 4 slots -> integer polynomial (scale
    Delta), via the canonical embedding."""
    roots = _roots()
    A = []
    b = []
    for j, w in enumerate(roots):
        A.append([ (w ** k).real for k in range(N)])
        b.append(vec[j])
        A.append([ (w ** k).imag for k in range(N)])
        b.append(0.0)
    coeffs = _solve(A, b)
    return [round(c * DELTA) for c in coeffs]


def decode(poly, scale=DELTA):
    roots = _roots()
    out = []
    for w in roots:
        v = sum(c * (w ** k) for k, c in enumerate(poly))
        out.append(v.real / scale)
    return out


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


def _psub(a, b, q):
    return [(x - y) % q for x, y in zip(a, b)]


def _center(v, q):
    return v - q if v > q // 2 else v


class CKKS:
    def __init__(self, seed=0):
        rng = random.Random(seed)
        self.rng = rng
        self.s = [rng.choice((-1, 0, 1)) for _ in range(N)]
        # evaluation key: RLWE encryptions of B^j * s^2
        s2 = _pmul(self.s, self.s, Q0)
        self.evk = []
        for j in range(NLIMB):
            pt = [(BASE ** j) * c for c in s2]
            self.evk.append(self._encrypt_raw(pt, Q0))

    def _encrypt_raw(self, pt, q):
        a = [self.rng.randrange(q) for _ in range(N)]
        e = [self.rng.choice((-1, 0, 1)) for _ in range(N)]
        b = _padd(_padd(pt, e, q),
                  [(-x) % q for x in _pmul(a, self.s, q)], q)
        return (a, b)

    def encrypt(self, vec):
        return self._encrypt_raw(encode(vec), Q0)

    def decrypt(self, ct, q=Q0, scale=DELTA):
        a, b = ct
        m = _padd(b, _pmul(a, self.s, q), q)
        return decode([_center(v, q) for v in m], scale)

    def add(self, c1, c2, q=Q0):
        return (_padd(c1[0], c2[0], q), _padd(c1[1], c2[1], q))

    def add_plain(self, ct, vec, q=Q0):
        pt = encode(vec)
        return (ct[0], _padd(ct[1], pt, q))

    def multiply(self, c1, c2):
        a1, b1 = c1
        a2, b2 = c2
        d0 = _pmul(b1, b2, Q0)
        d1 = _padd(_pmul(a1, b2, Q0), _pmul(a2, b1, Q0), Q0)
        d2 = _pmul(a1, a2, Q0)
        # relinearise: d2 = sum_j B^j * d2_j
        c0 = d0[:]
        c1 = d1[:]
        for j in range(NLIMB):
            limb = [ (v // (BASE ** j)) % BASE for v in d2]
            ea, eb = self.evk[j]
            c0 = _padd(c0, _pmul(limb, eb, Q0), Q0)
            c1 = _padd(c1, _pmul(limb, ea, Q0), Q0)
        # rescale: divide by Delta, drop to q1. The tuple
        # order is (a, b) like encrypt returns: c1 is the
        # a-component, c0 the b-component.
        a_new = [round(_center(v, Q0) / DELTA) % Q1 for v in c1]
        b_new = [round(_center(v, Q0) / DELTA) % Q1 for v in c0]
        return (a_new, b_new)


def ckks_demo() -> dict:
    ck = CKKS(seed=149)
    x = [1.5, 2.5, -0.5, 3.0]
    ct = ck.encrypt(x)
    # homomorphic (x + 1)^2
    one = ck.encrypt([1.0, 1.0, 1.0, 1.0])
    xp1 = ck.add(ct, one)
    sq = ck.multiply(xp1, xp1)
    got = ck.decrypt(sq, q=Q1)
    want = [(v + 1.0) ** 2 for v in x]
    err = [abs(g - w) for g, w in zip(got, want)]
    # plain add check, and a multiply-free decrypt check
    dec0 = ck.decrypt(ct)
    err0 = [abs(g - w) for g, w in zip(dec0, x)]
    return {"slots": NSLOT,
            "scale_bits": 20,
            "modulus_chain": [60, 40],
            "input": x,
            "computed": [round(v, 6) for v in got],
            "expected": want,
            "max_error": max(err),
            "encrypt_decrypt_max_error": max(err0),
            "relinearised": True,
            "rescaled": True}
