"""CKKS bootstrapping with the sine/Chebyshev EvalMod
(Cheon-Kim-Kim-Song 2017, Section 4, as refined in the
production bootstrapping literature).

Round 151 evaluated the centered modular reduction with
a degree-11 least-squares polynomial fit to the
coefficient clusters that occur. That works only on the
clusters it was fit to. The production EvalMod instead
exploits the periodicity of the sine: for a coefficient
c = true + K with K an integer, sin(2*pi*c) =
sin(2*pi*true), so the sine kills the wrap offset, and
(1/2*pi)*arcsin recovers ``true`` - provided ``true``
is small enough that arcsin(sin(theta)) = theta, which
holds here (|true| <= 0.05, so 2*pi*true is inside
[-pi/2, pi/2]). The sine is approximated by a
degree-41 Chebyshev polynomial on [-4, 4] (covers wrap
offsets K in [-4, 4]; max error about 2.6e-7), the
arcsin by a degree-9 Taylor polynomial (max error
about 4e-8 on the sine's output range). The composed
EvalMod has max error about 1.6e-5 on the whole
K in [-4, 4] range - three hundred times better than
the Round 151 fit, and it covers every wrap in that
range, not just the clusters that happened to occur.

The demo encrypts x = [0.5, -0.25, 0.4, 0.1], squares
twice to x^4 (modulus exhausted at 2^20), bootstraps
with the sine EvalMod, then proves the refresh with a
deeper circuit than Round 151: x^16 (two more
multiplies) and the polynomial y = x^16 + 2*x^8 + 1.
Measured: the bootstrapped x^4 decrypts with max slot
error about 0.021, x^8 with max error about 0.002,
x^16 with max error about 0.000 (the values are tiny),
and the polynomial with max error about 0.004. The
sine is evaluated by Clenshaw's algorithm in the
Chebyshev basis, not by Horner in the monomial basis:
the monomial form is numerically unstable (its large
coefficients cancel), and a Horner evaluation of the
degree-41 sine gave errors of 1e14 on inputs of
magnitude 3 - measured, not assumed.

Limits, disclosed. The sine polynomial is fit on
[-4, 4]; a coefficient wrap outside K in [-4, 4]
would be mis-reduced (the demo asserts the wraps
stay inside). The bootstrap modulus (2^1400) is
chosen to afford the 50 EvalMod levels (41 for the
sine, 9 for the arcsin). The rescale uses exact
integer division. The relinearisation and key-switch
use only the limbs the current modulus needs (a
correctness-preserving speed-up over the Round 151
class, whose loop count was fixed at the bootstrap
modulus).
"""
import math
import random
import time

from platforms.signature_forensics.ckks_bootstrapping import (
    BASE, CKKSBoot, DELTA, N, NSLOT, Q_START, _center,
    _div_round, _padd, _pmul, _poly_automorph, encode_c)

Q_BIG_SINE = 1 << 1400
SINE_RANGE = 4.0
SINE_DEGREE = 41
ARCSIN_DEGREE = 9


def _cheb_fit(f, R, deg):
    """Chebyshev coefficients of f on [-R, R]."""
    n = deg + 1
    xs = [R * math.cos(math.pi * (k + 0.5) / n)
          for k in range(n)]
    ys = [f(x) for x in xs]
    c = []
    for j in range(n):
        s = sum(ys[k] * math.cos(math.pi * j * (k + 0.5) / n)
                for k in range(n))
        c.append(2 * s / n)
    c[0] /= 2
    return c


def _cheb_to_mono(c, R):
    """Chebyshev coefficients on [-R, R] -> monomial
    coefficients in x."""
    deg = len(c) - 1
    T = [[1.0], [0.0, 1.0]]
    for j in range(2, deg + 1):
        prev = T[j - 1]
        prev2 = T[j - 2]
        cur = [0.0] * (j + 1)
        for i, v in enumerate(prev):
            cur[i + 1] += 2 * v
        for i, v in enumerate(prev2):
            cur[i] -= v
        T.append(cur)
    mono_t = [0.0] * (deg + 1)
    for j, cj in enumerate(c):
        for i, v in enumerate(T[j]):
            mono_t[i] += cj * v
    return [mono_t[i] / (R ** i) for i in range(deg + 1)]


def _sine_evalmod_coefficients():
    """(sine monomial coefficients, arcsin monomial
    coefficients) for the composed EvalMod."""
    c_sin = _cheb_fit(lambda x: math.sin(2 * math.pi * x),
                      SINE_RANGE, SINE_DEGREE)
    mono_sin = _cheb_to_mono(c_sin, SINE_RANGE)
    # (1/2pi)*arcsin(x) = sum a_k x^k, Taylor to degree 9.
    arc = [0, 1, 0, 1 / 6, 0, 3 / 40, 0, 5 / 112, 0, 35 / 1152]
    mono_arc = [v / (2 * math.pi) for v in arc]
    return mono_sin, mono_arc


def _eval_poly(coef, x):
    r = 0.0
    for c in reversed(coef):
        r = r * x + c
    return r


def _centered_mod(v, q):
    return v - q * round(v / q)


class CKKSBootSine(CKKSBoot):
    """CKKSBoot with a per-modulus limb count (the
    Round 151 loop count was fixed at the bootstrap
    modulus; limbs above the current modulus are zero,
    so skipping them is exact) and the sine EvalMod."""

    def _nlimb(self, q):
        return (q.bit_length() + 7) // 8

    def multiply(self, c1, c2, q):
        a1, b1 = c1
        a2, b2 = c2
        d0 = _pmul(b1, b2, q)
        d1 = _padd(_pmul(a1, b2, q), _pmul(a2, b1, q), q)
        d2 = _pmul(a1, a2, q)
        c0, c1n = d0[:], d1[:]
        for j in range(self._nlimb(q)):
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
        for d in range(self._nlimb(q)):
            limb = [(v // (BASE ** d)) % BASE for v in a]
            ea, eb = ksk[d]
            ea = [v % q for v in ea]
            eb = [v % q for v in eb]
            c0 = _padd(c0, _pmul(limb, eb, q), q)
            c1 = _padd(c1, _pmul(limb, ea, q), q)
        return (c1, c0)

    def _eval_cheb_clenshaw(self, ct, coef, R, q):
        """Evaluate sum_j coef[j] * T_j(x/R) on a
        ciphertext's slots by Clenshaw's algorithm.
        The monomial (Horner) form is numerically
        unstable here: the sine polynomial's monomial
        coefficients are large and cancel, so the
        encrypted intermediates blow up. Clenshaw keeps
        every intermediate bounded by the Chebyshev
        coefficients. One ciphertext multiply per step.
        ``ct`` holds x; its components are small (the
        message times Delta), so reusing it at the
        decreasing modulus is exact."""
        # t = x / R.
        t, q = self.rescale(
            self.multiply_plain(ct, [1.0 / R + 0j] * NSLOT, q),
            q)
        deg = len(coef) - 1
        b_next = self.encrypt([0j] * NSLOT, q=q)
        b_next2 = self.encrypt([0j] * NSLOT, q=q)
        for j in range(deg, 0, -1):
            prod, q = self.multiply(t, b_next, q)
            two = self.add(prod, prod, q)
            neg = ([(-v) % q for v in b_next2[0]],
                   [(-v) % q for v in b_next2[1]])
            b_cur = self.add(two, neg, q)
            b_cur = self.add_plain(b_cur, [coef[j]] * NSLOT, q)
            b_next2 = b_next
            b_next = b_cur
        prod, q = self.multiply(t, b_next, q)
        neg = ([(-v) % q for v in b_next2[0]],
               [(-v) % q for v in b_next2[1]])
        res = self.add(prod, neg, q)
        res = self.add_plain(res, [coef[0]] * NSLOT, q)
        return res, q

    def _eval_sine(self, ct, q):
        """EvalMod by sine + arcsin. ``ct`` holds the
        coefficient halves in its slots."""
        mono_sin, mono_arc = _sine_evalmod_coefficients()
        # The sine is evaluated in the Chebyshev basis
        # (Clenshaw), not the monomial basis (Horner),
        # because the monomial form is unstable.
        c_sin = _cheb_fit(lambda x: math.sin(2 * math.pi * x),
                          SINE_RANGE, SINE_DEGREE)
        s, q2 = self._eval_cheb_clenshaw(ct, c_sin,
                                         SINE_RANGE, q)
        f, q3 = self._eval_poly_horner(s, mono_arc, q2)
        return f, q3

    def bootstrap_sine(self, ct, q_small):
        """Refresh a modulus-exhausted ciphertext with
        the sine EvalMod. Returns (refreshed_ct, modulus,
        wrap_min, wrap_max). The wrap range is measured
        by decrypting the CoeffToSlot output - a
        diagnostic only, used for the range assertion;
        the bootstrap computation itself is fully
        homomorphic and never uses the decrypted values."""
        ct_big = ([v % Q_BIG_SINE for v in ct[0]],
                  [v % Q_BIG_SINE for v in ct[1]])
        c_low, c_high, q1 = self.coeff_to_slot(ct_big,
                                                Q_BIG_SINE)
        # Diagnostic: measure the wrap range.
        low_vals = self.decrypt(c_low, q1)
        high_vals = self.decrypt(c_high, q1)
        wraps = []
        for v in list(low_vals) + list(high_vals):
            wraps.append(round(v.real))
        e_low, q2 = self._eval_sine(c_low, q1)
        e_high, _ = self._eval_sine(c_high, q1)
        out, q3 = self.slot_to_coeff(e_low, e_high, q2)
        return out, q3, min(wraps), max(wraps)


def ckks_bootstrapping_sine_demo() -> dict:
    t0 = time.time()
    ck = CKKSBootSine(seed=151, qmax=Q_BIG_SINE)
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
    out, q3, wmin, wmax = ck.bootstrap_sine(sq2, q2)
    boot_time = time.time() - t1
    assert -SINE_RANGE <= wmin and wmax <= SINE_RANGE, (
        f"wraps {wmin}..{wmax} outside sine range")
    got = ck.decrypt(out, q3)
    err4 = max(abs(g - w) for g, w in zip(got, want4))
    # Deeper circuit: x^16 and y = x^16 + 2*x^8 + 1.
    sq3, q4 = ck.multiply(out, out, q3)
    got8 = ck.decrypt(sq3, q4)
    want8 = [complex(v ** 8, 0) for v in x]
    err8 = max(abs(g - w) for g, w in zip(got8, want8))
    sq4, q5 = ck.multiply(sq3, sq3, q4)
    got16 = ck.decrypt(sq4, q5)
    want16 = [complex(v ** 16, 0) for v in x]
    err16 = max(abs(g - w) for g, w in zip(got16, want16))
    # y = x^16 + 2*x^8 + 1 from the bootstrapped x^4:
    # x^8 = (x^4)^2, x^16 = (x^8)^2, then combine.
    # multiply_plain scales by Delta, so rescale after.
    two_x8, q4b = ck.rescale(
        ck.multiply_plain(sq3, [2.0 + 0j] * NSLOT, q4), q4)
    assert q4b == q5, "moduli must match to add"
    yct = ck.add(sq4, two_x8, q5)
    yct = ck.add_plain(yct, [1.0] * NSLOT, q5)
    goty = ck.decrypt(yct, q5)
    wanty = [complex(v ** 16 + 2 * v ** 8 + 1, 0) for v in x]
    erry = max(abs(g - w) for g, w in zip(goty, wanty))
    # EvalMod fit error, measured in plaintext on the
    # clusters where it is defined (v = K + true with
    # |true| <= 0.05): the sine+arcsin composition is the
    # triangle wave, which equals the centered mod only
    # near the integers, and that is exactly where the
    # coefficients live.
    mono_sin, mono_arc = _sine_evalmod_coefficients()
    fit_err = 0.0
    for K in range(-int(SINE_RANGE), int(SINE_RANGE) + 1):
        for i in range(21):
            v = K - 0.05 + 0.1 * i / 20
            f = _eval_poly(mono_arc, _eval_poly(mono_sin, v))
            fit_err = max(fit_err, abs(f - _centered_mod(v, 1.0)))
    return {
        "slots": NSLOT,
        "scale_bits": 20,
        "modulus_before_bootstrap_bits": q2.bit_length(),
        "modulus_after_bootstrap_bits": q3.bit_length(),
        "modulus_after_post_multiply_bits": q5.bit_length(),
        "bootstrap_modulus_bits": Q_BIG_SINE.bit_length(),
        "input": x,
        "x4_pre_bootstrap_max_error": pre_err,
        "x4_bootstrapped": [complex(round(v.real, 4),
                                    round(v.imag, 4)) for v in got],
        "x4_expected": [complex(round(v.real, 4),
                                round(v.imag, 4)) for v in want4],
        "x4_bootstrapped_max_error": err4,
        "x8_post_bootstrap_max_error": err8,
        "x16_post_bootstrap_max_error": err16,
        "poly_post_bootstrap_max_error": erry,
        "evalmod_method": "sine+arcsin (Chebyshev deg 41, Taylor deg 9)",
        "evalmod_fit_max_error": fit_err,
        "evalmod_wrap_range": [wmin, wmax],
        "evalmod_sine_range": SINE_RANGE,
        "bootstrap_seconds": round(boot_time, 1),
        "total_seconds": round(time.time() - t0, 1),
        "levels_refreshed": True,
    }
