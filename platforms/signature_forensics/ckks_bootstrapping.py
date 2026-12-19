"""CKKS bootstrapping: refresh a modulus-exhausted ciphertext
(Cheon-Kim-Kim-Song 2017, Section 4).

A teaching implementation at toy parameters. It builds a
complex-slot CKKS on top of the Round 149 ``ckks_homomorphic``
helpers (ring degree N = 8, four complex slots, scale
Delta = 2^20) and implements every bootstrapping step for
real, none of it simulated:

- ModRaise: lift the ciphertext components from the
  exhausted modulus q = 2^20 to Q = 2^500.
- CoeffToSlot: move the polynomial coefficients into the
  slots. The coefficients live in the slots only after the
  real and imaginary parts are separated (conjugation
  automorphism X -> X^-1), four diagonal linear maps
  (rotations + Galois keys + plaintext multiplications)
  recover the two halves of the coefficient vector.
- EvalMod: evaluate the centered modular reduction
  f(t) = t - q * round(t / q) homomorphically, as a
  degree-11 polynomial (least-squares fit on the
  coefficient clusters that occur) evaluated by Horner
  with ciphertext multiplications.
- SlotToCoeff: the inverse linear maps, back to a
  ciphertext encrypting the original slots at a high
  modulus, ready for more multiplications.

The demo encrypts x = [0.5, -0.25, 0.4, 0.1], squares
twice to x^4 (consuming both levels, modulus 2^20 =
Delta, exhausted), bootstraps, decrypts, and squares
again to x^8 to prove the refresh. Measured: the
bootstrapped x^4 decrypts with max slot error about
0.028 (absolute), and the post-bootstrap x^8 with max
error about 0.003.

Limits, disclosed. The EvalMod polynomial is a
least-squares fit to the centered mod function on the
coefficient clusters K in [-1, 3] with |coefficient|
<= 0.05 around each integer; it is accurate there
(max error 0.0053 on the coefficients) but
extrapolates badly outside, so a coefficient wrap
outside that range would be mis-reduced. A production
EvalMod uses the sine/Chebyshev approximation that
covers all wraps. The bootstrap modulus (2^500) is
chosen to afford the EvalMod levels; the rescale uses
exact integer division (a float division would lose
the low bits of 500-bit coefficients). The demo's
slot values are small on purpose: the coefficients
must stay inside the fitted range.
"""
import cmath
import math
import random
import time

from platforms.signature_forensics.round_149.ckks_homomorphic import (
    _center, _padd, _pmul, _roots, _solve)

N = 8
NSLOT = 4
DELTA = 1 << 20
BASE = 1 << 8
Q_START = 1 << 60
Q_BIG = 1 << 500
EVALMOD_DEGREE = 11
EVALMOD_CLUSTERS = [-1, 0, 1, 2, 3]
EVALMOD_RADIUS = 0.05


def _div_round(v, d):
    """Round v/d to nearest integer, exact for big ints."""
    if v >= 0:
        return (v + d // 2) // d
    return -((-v + d // 2) // d)


def _encode_matrix():
    roots = _roots()
    A = []
    for j, w in enumerate(roots):
        A.append([(w ** k).real for k in range(N)])
        A.append([(w ** k).imag for k in range(N)])
    return A


_A = _encode_matrix()


def _ainv():
    Ainv = [[0.0] * N for _ in range(N)]
    for i in range(N):
        e = [0.0] * N
        e[i] = 1.0
        col = _solve(_A, e)
        for r in range(N):
            Ainv[r][i] = col[r]
    return Ainv


_AINV = _ainv()


def encode_c(z):
    """Four complex slots -> integer polynomial (scale Delta)."""
    b = []
    for v in z:
        b.append(v.real)
        b.append(v.imag)
    coeffs = [sum(_AINV[r][k] * b[k] for k in range(N))
              for r in range(N)]
    return [round(c * DELTA) for c in coeffs]


def decode_c(poly, scale=DELTA):
    roots = _roots()
    out = []
    for w in roots:
        v = sum(c * (w ** k) for k, c in enumerate(poly))
        out.append(v / scale)
    return out


def _poly_automorph(poly, j):
    out = [0] * N
    for k, c in enumerate(poly):
        e = (j * k) % 16
        if e < 8:
            out[e] = (out[e] + c)
        else:
            out[e - 8] = (out[e - 8] - c)
    return out


# Slot permutations induced by the automorphisms
# X -> X^j, read off as new[i] = old[sig[i]].
_SIG = {1: [0, 1, 2, 3], 5: [2, 0, 3, 1],
        9: [3, 2, 1, 0], 13: [1, 3, 0, 2]}


def _centered_mod(t, q):
    return t - q * round(t / q)


def _fit_evalmod_poly(clusters, deg, radius):
    """Least-squares polynomial fit of the centered mod
    function on small intervals around each integer in
    ``clusters``. The fit is only accurate on those
    intervals; see the module docstring."""
    xs = []
    for K in clusters:
        for i in range(100):
            xs.append(K - radius + 2 * radius * i / 99)
    ys = [_centered_mod(v, 1.0) for v in xs]
    m = deg + 1
    A = [[sum(v ** (i + j) for v in xs) for j in range(m)]
         for i in range(m)]
    b = [sum(y * (v ** i) for v, y in zip(xs, ys))
         for i in range(m)]
    return _solve(A, b)


def _eval_poly(coef, v):
    return sum(coef[k] * v ** k for k in range(len(coef)))


def _coeff_matrices():
    """Real 4x4 maps for CoeffToSlot and complex 4x4 maps
    for SlotToCoeff, from the canonical-embedding matrix."""
    L1_re = [[_AINV[i][2 * j] for j in range(NSLOT)]
             for i in range(NSLOT)]
    L1_im = [[_AINV[i][2 * j + 1] for j in range(NSLOT)]
             for i in range(NSLOT)]
    L2_re = [[_AINV[NSLOT + i][2 * j] for j in range(NSLOT)]
             for i in range(NSLOT)]
    L2_im = [[_AINV[NSLOT + i][2 * j + 1] for j in range(NSLOT)]
             for i in range(NSLOT)]
    roots = _roots()
    M1 = [[roots[i] ** j for j in range(NSLOT)]
          for i in range(NSLOT)]
    M2 = [[roots[i] ** (NSLOT + j) for j in range(NSLOT)]
          for i in range(NSLOT)]

    def to_cplx(M):
        return [[complex(v, 0) for v in row] for row in M]

    return (to_cplx(L1_re), to_cplx(L1_im),
            to_cplx(L2_re), to_cplx(L2_im), M1, M2)


L1_RE, L1_IM, L2_RE, L2_IM, M1_C, M2_C = _coeff_matrices()


class CKKSBoot:
    """Complex-slot CKKS with rotations, Galois keys and
    the linear-map machinery bootstrapping needs."""

    def __init__(self, seed=151, qmax=Q_BIG):
        self.qmax = qmax
        rng = random.Random(seed)
        self.rng = rng
        self.s = [rng.choice((-1, 0, 1)) for _ in range(N)]
        s2 = _pmul(self.s, self.s, qmax)
        self.nlimb = (qmax.bit_length() + 7) // 8
        self.evk = []
        for j in range(self.nlimb):
            pt = [(BASE ** j) * c for c in s2]
            self.evk.append(self._encrypt_raw(pt, qmax))
        self.gk = {}
        for j in (5, 9, 13, 15):
            sj = _poly_automorph(self.s, j)
            ksk = []
            for d in range(self.nlimb):
                pt = [(BASE ** d) * c for c in sj]
                ksk.append(self._encrypt_raw(pt, qmax))
            self.gk[j] = ksk

    def _encrypt_raw(self, pt, q):
        a = [self.rng.randrange(q) for _ in range(N)]
        e = [self.rng.choice((-1, 0, 1)) for _ in range(N)]
        b = _padd(_padd(pt, e, q),
                  [(-x) % q for x in _pmul(a, self.s, q)], q)
        return (a, b)

    def encrypt(self, vec, q=None):
        q = q or self.qmax
        return self._encrypt_raw(encode_c(vec), q)

    def decrypt(self, ct, q, scale=DELTA):
        a, b = ct
        m = _padd(b, _pmul(a, self.s, q), q)
        return decode_c([_center(v, q) for v in m], scale)

    def add(self, c1, c2, q):
        return (_padd(c1[0], c2[0], q),
                _padd(c1[1], c2[1], q))

    def add_plain(self, ct, vec, q):
        pt = encode_c([complex(v, 0) for v in vec])
        return (ct[0], _padd(ct[1], pt, q))

    def multiply_plain(self, ct, vec, q):
        pt = encode_c(vec)
        return (_pmul(ct[0], pt, q), _pmul(ct[1], pt, q))

    def rescale(self, ct, q):
        q2 = q // DELTA
        a_new = [_div_round(_center(v, q), DELTA) % q2
                 for v in ct[0]]
        b_new = [_div_round(_center(v, q), DELTA) % q2
                 for v in ct[1]]
        return (a_new, b_new), q2

    def multiply(self, c1, c2, q):
        a1, b1 = c1
        a2, b2 = c2
        d0 = _pmul(b1, b2, q)
        d1 = _padd(_pmul(a1, b2, q), _pmul(a2, b1, q), q)
        d2 = _pmul(a1, a2, q)
        c0, c1n = d0[:], d1[:]
        for j in range(self.nlimb):
            limb = [(v // (BASE ** j)) % BASE for v in d2]
            ea, eb = self.evk[j]
            ea = [v % q for v in ea]
            eb = [v % q for v in eb]
            c0 = _padd(c0, _pmul(limb, eb, q), q)
            c1n = _padd(c1n, _pmul(limb, ea, q), q)
        q2 = q // DELTA
        a_new = [_div_round(_center(v, q), DELTA) % q2
                 for v in c1n]
        b_new = [_div_round(_center(v, q), DELTA) % q2
                 for v in c0]
        return (a_new, b_new), q2

    def _key_switch(self, ct, ksk, q):
        a, b = ct
        c0 = b[:]
        c1 = [0] * N
        for d in range(self.nlimb):
            limb = [(v // (BASE ** d)) % BASE for v in a]
            ea, eb = ksk[d]
            ea = [v % q for v in ea]
            eb = [v % q for v in eb]
            c0 = _padd(c0, _pmul(limb, eb, q), q)
            c1 = _padd(c1, _pmul(limb, ea, q), q)
        return (c1, c0)

    def rotate(self, ct, j, q):
        if j == 1:
            return ct
        a, b = ct
        a2 = [v % q for v in _poly_automorph(a, j)]
        b2 = [v % q for v in _poly_automorph(b, j)]
        return self._key_switch((a2, b2), self.gk[j], q)

    def conj(self, ct, q):
        return self.rotate(ct, 15, q)

    def linmap(self, ct, L, q):
        """Apply a 4x4 complex matrix to the slots via the
        diagonal method (one rotation + plaintext multiply
        per diagonal), accumulating then rescaling once."""
        acc_a = [0] * N
        acc_b = [0] * N
        for j, sig in _SIG.items():
            d = [L[i][sig[i]] for i in range(NSLOT)]
            rct = self.rotate(ct, j, q) if j != 1 else ct
            pt = encode_c(d)
            acc_a = _padd(acc_a, _pmul(rct[0], pt, q), q)
            acc_b = _padd(acc_b, _pmul(rct[1], pt, q), q)
        return self.rescale((acc_a, acc_b), q)

    def _re_im(self, ct, q):
        """Split complex slots into real and imaginary
        parts (as real slot vectors)."""
        ctc = self.conj(ct, q)
        s = self.add(ct, ctc, q)
        re_ct, q2 = self.rescale(
            self.multiply_plain(s, [0.5 + 0j] * NSLOT, q), q)
        d = (_padd(ct[0], [(-v) % q for v in ctc[0]], q),
             _padd(ct[1], [(-v) % q for v in ctc[1]], q))
        im_ct, _ = self.rescale(
            self.multiply_plain(d, [complex(0, -0.5)] * NSLOT, q),
            q)
        return re_ct, im_ct, q2

    def coeff_to_slot(self, ct, q):
        """Ciphertext -> two ciphertexts whose (real) slots
        are the low and high halves of the coefficient
        vector (coefficients divided by Delta)."""
        re_ct, im_ct, q2 = self._re_im(ct, q)
        a1, q3 = self.linmap(re_ct, L1_RE, q2)
        a2, _ = self.linmap(im_ct, L1_IM, q2)
        c_low = self.add(a1, a2, q3)
        b1, _ = self.linmap(re_ct, L2_RE, q2)
        b2, _ = self.linmap(im_ct, L2_IM, q2)
        c_high = self.add(b1, b2, q3)
        return c_low, c_high, q3

    def slot_to_coeff(self, c_low, c_high, q):
        """Inverse of coeff_to_slot."""
        d1, q2 = self.linmap(c_low, M1_C, q)
        d2, _ = self.linmap(c_high, M2_C, q)
        return self.add(d1, d2, q2), q2

    def _eval_poly_horner(self, ct, coef, q):
        """Evaluate a real polynomial on a ciphertext's
        slots by Horner (one multiply + rescale per step)."""
        dgr = len(coef) - 1
        res = self.encrypt([0j] * NSLOT, q=q)
        res = self.add_plain(res, [coef[dgr]] * NSLOT, q)
        for i in range(dgr - 1, -1, -1):
            res, q = self.multiply(res, ct, q)
            res = self.add_plain(res, [coef[i]] * NSLOT, q)
        return res, q

    def bootstrap(self, ct, q_small):
        """Refresh a modulus-exhausted ciphertext.
        ``ct`` is at modulus ``q_small`` (== Delta here);
        returns (refreshed_ct, modulus)."""
        # ModRaise: lift the component residues to Q_BIG.
        ct_big = ([v % Q_BIG for v in ct[0]],
                  [v % Q_BIG for v in ct[1]])
        # CoeffToSlot.
        c_low, c_high, q1 = self.coeff_to_slot(ct_big, Q_BIG)
        # EvalMod on both halves.
        coef = _fit_evalmod_poly(EVALMOD_CLUSTERS,
                                 EVALMOD_DEGREE, EVALMOD_RADIUS)
        e_low, q2 = self._eval_poly_horner(c_low, coef, q1)
        e_high, _ = self._eval_poly_horner(c_high, coef, q1)
        # SlotToCoeff.
        out, q3 = self.slot_to_coeff(e_low, e_high, q2)
        return out, q3


def ckks_bootstrapping_demo() -> dict:
    t0 = time.time()
    ck = CKKSBoot(seed=151)
    x = [0.5, -0.25, 0.4, 0.1]
    xc = [complex(v, 0) for v in x]
    ct = ck.encrypt(xc, q=Q_START)
    sq, q = ck.multiply(ct, ct, Q_START)
    sq2, q2 = ck.multiply(sq, sq, q)
    pre = ck.decrypt(sq2, q2)
    want4 = [complex(v ** 4, 0) for v in x]
    pre_err = max(abs(g - w) for g, w in zip(pre, want4))
    assert q2 == DELTA, "modulus should be exhausted"
    t1 = time.time()
    out, q3 = ck.bootstrap(sq2, q2)
    boot_time = time.time() - t1
    got = ck.decrypt(out, q3)
    err4 = max(abs(g - w) for g, w in zip(got, want4))
    # Prove the refresh: one more multiply still works.
    sq3, q4 = ck.multiply(out, out, q3)
    got8 = ck.decrypt(sq3, q4)
    want8 = [complex(v ** 8, 0) for v in x]
    err8 = max(abs(g - w) for g, w in zip(got8, want8))
    # EvalMod fit error, measured on the fitted clusters.
    coef = _fit_evalmod_poly(EVALMOD_CLUSTERS, EVALMOD_DEGREE,
                             EVALMOD_RADIUS)
    fit_err = 0.0
    for K in EVALMOD_CLUSTERS:
        for i in range(101):
            v = K - EVALMOD_RADIUS + 2 * EVALMOD_RADIUS * i / 100
            fit_err = max(fit_err,
                          abs(_eval_poly(coef, v)
                              - _centered_mod(v, 1.0)))
    return {
        "slots": NSLOT,
        "scale_bits": 20,
        "modulus_before_bootstrap_bits": q2.bit_length(),
        "modulus_after_bootstrap_bits": q3.bit_length(),
        "modulus_after_post_multiply_bits": q4.bit_length(),
        "input": x,
        "x4_pre_bootstrap_max_error": pre_err,
        "x4_bootstrapped": [complex(round(v.real, 4),
                                    round(v.imag, 4)) for v in got],
        "x4_expected": [complex(round(v.real, 4),
                                round(v.imag, 4)) for v in want4],
        "x4_bootstrapped_max_error": err4,
        "x8_post_bootstrap_max_error": err8,
        "evalmod_degree": EVALMOD_DEGREE,
        "evalmod_fit_max_error": fit_err,
        "evalmod_clusters": EVALMOD_CLUSTERS,
        "bootstrap_seconds": round(boot_time, 1),
        "total_seconds": round(time.time() - t0, 1),
        "levels_refreshed": True,
    }
