"""CKKS wide EvalMod (R = 8) and a deep post-bootstrap
circuit (Round 153).

Round 152 built the production EvalMod (sine/Chebyshev,
Clenshaw) on the wrap range [-4, 4] with a degree-41
sine. This round widens the range to [-8, 8]: the sine
needs a degree-71 Chebyshev polynomial there
(measured max error 1.4e-07; degree 51 gives 0.19,
degree 61 gives 5.5e-04 - both too big). The bootstrap
modulus grows to 2^2000 to afford the about 81
EvalMod levels (1 rescale + 71 Clenshaw + 9 arcsin)
plus CoeffToSlot/SlotToCoeff and a usable remainder.

The post-bootstrap circuit is a deep Horner
evaluation of the geometric series p(t) = sum_{k=0}^{13}
t^k in t = x^4 (13 multiplies, values staying near 1,
so nothing underflows). Horner needs both operands at
the same modulus at every step, while the running
result loses a level per multiply and t does not, so
t is modulus-dropped (components taken mod the current
q) before each multiply - a plain modulus drop, not a
rescale, valid because the message is small, and
disclosed as the level-management trick it is.

A second bootstrap on a post-bootstrap ciphertext
does NOT work with this toy (measured, and the
attempt is documented rather than silently dropped):
bootstrapping x^8 or x^16 after the first refresh
returns CoeffToSlot wraps of order 2^250 and a
decrypted error of order 1e84, on both the Round 152
class (Q_BIG 2^1400) and this subclass (2^2000). A
fresh ciphertext bootstraps fine a second time, and
the Galois rotation in isolation is correct on a
post-bootstrap ciphertext (rotate by 5 then by its
inverse 13 recovers x^8 with error 0.009), so the
failure is inside the CoeffToSlot _re_im/linmap
rescale pipeline at a large input modulus, and its
root cause is not yet identified. A real double
bootstrap therefore stays an open problem for this
toy; the wide EvalMod and the deep circuit are the
shipped advances.
"""
import math
import time

from platforms.signature_forensics.ckks_bootstrapping import (
    DELTA, NSLOT, Q_START)
from platforms.signature_forensics.ckks_bootstrapping_sine import (
    CKKSBootSine, _cheb_fit, _eval_poly,
    _sine_evalmod_coefficients)

Q_BIG_WIDE = 1 << 2000
RANGE_WIDE = 8.0
DEGREE_WIDE = 71
ARCSIN_DEGREE = 9
HORNER_TERMS = 13


def _sine_coefficients_wide():
    """(sine Chebyshev coefficients on [-8, 8] at
    degree 71, arcsin monomial coefficients)."""
    c_sin = _cheb_fit(lambda x: math.sin(2 * math.pi * x),
                      RANGE_WIDE, DEGREE_WIDE)
    mono_sin, mono_arc = _sine_evalmod_coefficients()
    return c_sin, mono_arc


class CKKSWideEvalMod(CKKSBootSine):
    """CKKSBootSine with the wider, higher-degree
    EvalMod and a 2^2000 bootstrap modulus."""

    def _eval_sine_wide(self, ct, q):
        c_sin, mono_arc = _sine_coefficients_wide()
        s, q2 = self._eval_cheb_clenshaw(ct, c_sin,
                                         RANGE_WIDE, q)
        f, q3 = self._eval_poly_horner(s, mono_arc, q2)
        return f, q3

    def bootstrap_wide(self, ct, q_small):
        """Refresh with the R = 8 EvalMod. Returns
        (refreshed_ct, modulus, wrap_min, wrap_max)."""
        ct_big = ([v % Q_BIG_WIDE for v in ct[0]],
                  [v % Q_BIG_WIDE for v in ct[1]])
        c_low, c_high, q1 = self.coeff_to_slot(ct_big,
                                               Q_BIG_WIDE)
        low_vals = self.decrypt(c_low, q1)
        high_vals = self.decrypt(c_high, q1)
        wraps = []
        for v in list(low_vals) + list(high_vals):
            wraps.append(round(v.real))
        e_low, q2 = self._eval_sine_wide(c_low, q1)
        e_high, _ = self._eval_sine_wide(c_high, q1)
        out, q3 = self.slot_to_coeff(e_low, e_high, q2)
        return out, q3, min(wraps), max(wraps)


def _clenshaw_eval(coef, x, R):
    """Plaintext Clenshaw evaluation of sum_j coef[j] *
    T_j(x/R) - the same basis the encrypted EvalMod
    uses. The monomial/Horner form is unusable here:
    at degree 71 its large cancelling coefficients
    give a plaintext fit error of order 1e40."""
    t = x / R
    b_next = 0.0
    b_next2 = 0.0
    for j in range(len(coef) - 1, 0, -1):
        b_cur = 2 * t * b_next - b_next2 + coef[j]
        b_next2 = b_next
        b_next = b_cur
    return t * b_next - b_next2 + coef[0]


def _mod_drop(ct, q):
    """Drop a ciphertext to a smaller modulus by
    taking its components mod q. Not a rescale: the
    message is untouched, which is valid because the
    message is small (decryption is mod q and the
    message plus noise is far below q)."""
    return ([v % q for v in ct[0]], [v % q for v in ct[1]])
    """Drop a ciphertext to a smaller modulus by
    taking its components mod q. Not a rescale: the
    message is untouched, which is valid because the
    message is small (decryption is mod q and the
    message plus noise is far below q)."""
    return ([v % q for v in ct[0]], [v % q for v in ct[1]])


def ckks_wide_evalmod_demo() -> dict:
    t0 = time.time()
    ck = CKKSWideEvalMod(seed=151, qmax=Q_BIG_WIDE)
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
    out, q3, wmin, wmax = ck.bootstrap_wide(sq2, q2)
    boot_time = time.time() - t1
    assert -RANGE_WIDE <= wmin and wmax <= RANGE_WIDE, (
        f"wraps {wmin}..{wmax} outside sine range")
    got4 = ck.decrypt(out, q3)
    err4 = max(abs(g - w) for g, w in zip(got4, want4))
    # Continuity checks: x^8 and x^16 after the refresh.
    sq3, q4 = ck.multiply(out, out, q3)
    got8 = ck.decrypt(sq3, q4)
    want8 = [complex(v ** 8, 0) for v in x]
    err8 = max(abs(g - w) for g, w in zip(got8, want8))
    sq4, q5 = ck.multiply(sq3, sq3, q4)
    got16 = ck.decrypt(sq4, q5)
    want16 = [complex(v ** 16, 0) for v in x]
    err16 = max(abs(g - w) for g, w in zip(got16, want16))
    # Deep circuit: p(t) = sum_{k=0}^{13} t^k in t = x^4
    # by Horner (13 multiplies). t is modulus-dropped
    # to the running result's modulus at every step.
    tct = out
    tq = q3
    one_ct = ck.encrypt([1.0 + 0j] * NSLOT, q=tq)
    res = one_ct
    rq = tq
    for _ in range(HORNER_TERMS):
        t_drop = _mod_drop(tct, rq)
        res, rq = ck.multiply(res, t_drop, rq)
        res = ck.add_plain(res, [1.0] * NSLOT, rq)
    gotp = ck.decrypt(res, rq)
    wantp = [complex(sum((v ** 4) ** k
                         for k in range(HORNER_TERMS + 1)), 0)
             for v in x]
    errp = max(abs(g - w) for g, w in zip(gotp, wantp))
    # EvalMod fit error on the clusters, as in Round 152
    # - but evaluated by Clenshaw in the Chebyshev basis,
    # the same basis the encrypted EvalMod uses.
    c_sin, mono_arc = _sine_coefficients_wide()
    fit_err = 0.0
    for K in range(-int(RANGE_WIDE), int(RANGE_WIDE) + 1):
        for i in range(21):
            v = K - 0.05 + 0.1 * i / 20
            f = _eval_poly(mono_arc,
                           _clenshaw_eval(c_sin, v,
                                          RANGE_WIDE))
            fit_err = max(fit_err, abs(f - (v - round(v))))
    return {
        "slots": NSLOT,
        "scale_bits": 20,
        "evalmod_range": RANGE_WIDE,
        "evalmod_sine_degree": DEGREE_WIDE,
        "evalmod_fit_max_error": fit_err,
        "bootstrap_modulus_bits": Q_BIG_WIDE.bit_length(),
        "modulus_before_bootstrap_bits": q2.bit_length(),
        "modulus_after_bootstrap_bits": q3.bit_length(),
        "bootstrap_wrap_range": [wmin, wmax],
        "bootstrap_seconds": round(boot_time, 1),
        "x4_pre_bootstrap_max_error": pre_err,
        "x4_bootstrapped_max_error": err4,
        "x8_post_bootstrap_max_error": err8,
        "x16_post_bootstrap_max_error": err16,
        "horner_terms": HORNER_TERMS,
        "horner_multiplies": HORNER_TERMS,
        "horner_max_error": errp,
        "modulus_after_horner_bits": rq.bit_length(),
        "levels_refreshed": True,
        "total_seconds": round(time.time() - t0, 1),
    }
