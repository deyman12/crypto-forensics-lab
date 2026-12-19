"""CKKS quadruple bootstrap + EvalMod over [-16, 16] (Round 156).

Round 155 shipped the triple bootstrap: three sequential
bootstraps with the Round 154 exhaustion precondition (14
multiplies by encrypt(1) before bootstraps 2 and 3), x^4
errors 0.0314 -> 0.0596 -> 0.0814 - additive growth of
about +0.028 then +0.022 per refresh, x^8 after the third
0.00681. This round does two things at once: a fourth
sequential bootstrap (exhaustion before bootstraps 2, 3
and 4), and a widening of the EvalMod sine range from
[-8, 8] to [-16, 16].

The degree sweep at [-16, 16], repeated the way Round 153
did it at [-8, 8] (plaintext Clenshaw evaluation of the
composed sine+arcsin EvalMod on v = K + true, |true| <=
0.05, K in [-16, 16]):

    degree  71: fit error 1.6e+08   (no fit at all)
    degree  91: fit error 1.2e+05
    degree 101: fit error 4.7e+18
    degree 111: fit error 1.7e+06
    degree 121: fit error 9.7e-03
    degree 131: fit error 1.5e-05
    degree 141: fit error 9.4e-09
    degree 151: fit error 9.5e-09
    degree 161: fit error 9.4e-09

Degree 141 is the first that reaches the floor, and the
floor is not the sine: above degree 141 the error stays
at ~9.4e-09, which is the degree-9 arcsin Taylor error at
|sin(2*pi*v)| <= sin(0.1*pi) ~= 0.309. So the sine needs
degree 141 on [-16, 16] (vs 71 on [-8, 8]), and the
composed EvalMod fit error is 9.4e-09 - better than Round
153's 1.4e-07 at [-8, 8], because the arcsin floor is
the same while the sine truncation is pushed below it.

The cost of widening. The EvalMod consumes 1 rescale +
(degree + 2) Clenshaw levels + 9 arcsin levels, plus 3
levels for CoeffToSlot/SlotToCoeff, so degree 141 needs
155 levels against degree 71's 85. The bootstrap modulus
grows from 2^2000 to 2^3400 (155 levels + a 15-level /
2^300 remainder, the remainder being exactly the 14
levels the next exhaustion consumes plus one spare).
Each bootstrap is therefore roughly 3x the work of a
Round 153 bootstrap, and the four of them run in about
100 s total (measured below: 23.0, 25.7 and 27.5 s for
the instrumented bootstraps 2-4), against the triple
demo's 18 s.

What the widening buys, honestly assessed, is headroom
rather than a new capability in this demo: with the
exhaustion precondition the wraps stay in [0, 3] at every
bootstrap, far inside both [-8, 8] and [-16, 16]. The
wraps scale as 3 * q_in / DELTA, so [-16, 16] tolerates
bootstrapping at q_in up to about 2^22.4 instead of
2^20 - but this toy exhausts in 20-bit levels, so the
reachable moduli are DELTA or DELTA * 2^20, and no
reachable level lands inside the widened range's extra
headroom. The widening is insurance against a caller
that exhausts to a few bits above DELTA, not a shorter
exhaustion path; its price is the 2^3400 modulus and
the ~3x bootstrap cost. A useable shortcut would need
finer-grained levels (a smaller DELTA) or a different
exhaustion step, which is left open.

The fourth bootstrap, measured below. The x^4 error
after each bootstrap is 0.0239 -> 0.0375 -> 0.0600 ->
0.0635, i.e. per-bootstrap increments of +0.0136,
+0.0225 and +0.0034. The naive extrapolation from
Round 155 (a steady +0.02 per refresh, putting the
fourth past the 0.1 line) does NOT hold: the fourth
refresh adds almost nothing, and the total 0.0635 stays
below the 0.1 usable bound, with x^8 after the fourth
at 0.0055 (below 0.01) and x^16 at 2.5e-05. Two things
are worth noting honestly. First, the increments are
noisy, not a clean additive constant - the max error
over 4 slots of accumulated random noise does not grow
linearly, so "four refreshes stay usable" is a
measurement on this seed and input, not a guarantee
for other inputs. Second, the first bootstrap here
(0.0239) is already better than Round 155's first
(0.0314); the same seed 151 draws different key/noise
material at the larger qmax, so part of the difference
is a different noise realisation, not the wider EvalMod
(the fit error 9.4e-09 vs 1.4e-07 is far below either
bootstrap's noise). The deep-circuit caveat from Round
155 carries over: values far below 1 underflow the
noise floor on repeated squaring.
"""
import math
import time

from platforms.signature_forensics.ckks_bootstrapping import (
    DELTA, NSLOT, Q_START, _center, _padd, _pmul,
    L1_IM, L1_RE, L2_IM, L2_RE)
from platforms.signature_forensics.ckks_bootstrapping_sine import (
    _cheb_fit, _eval_poly, _sine_evalmod_coefficients)
from platforms.signature_forensics.round_154.ckks_double_bootstrap_rootcause import (
    _exhaust_by_one, _linmap_plain)
from platforms.signature_forensics.ckks_wide_evalmod import (
    CKKSWideEvalMod, _clenshaw_eval)

Q_BIG_WIDE16 = 1 << 3400
RANGE_WIDE16 = 16.0
DEGREE_WIDE16 = 141
ARCSIN_DEGREE = 9
SEED = 151
# Degrees swept at [-16, 16] in the demo, the way Round 153
# swept at [-8, 8].
SWEEP_DEGREES = (71, 91, 101, 111, 121, 131, 141, 151, 161)


def _sine_coefficients_wide16():
    """(sine Chebyshev coefficients on [-16, 16] at
    degree 141, arcsin monomial coefficients)."""
    c_sin = _cheb_fit(lambda x: math.sin(2 * math.pi * x),
                      RANGE_WIDE16, DEGREE_WIDE16)
    _, mono_arc = _sine_evalmod_coefficients()
    return c_sin, mono_arc


class CKKSWide16EvalMod(CKKSWideEvalMod):
    """CKKSWideEvalMod with the [-16, 16], degree-141
    EvalMod and a 2^3400 bootstrap modulus."""

    def _eval_sine_wide16(self, ct, q):
        c_sin, mono_arc = _sine_coefficients_wide16()
        s, q2 = self._eval_cheb_clenshaw(ct, c_sin,
                                         RANGE_WIDE16, q)
        f, q3 = self._eval_poly_horner(s, mono_arc, q2)
        return f, q3

    def bootstrap_wide16(self, ct, q_small):
        """Refresh with the R = 16 EvalMod. Returns
        (refreshed_ct, modulus, wrap_min, wrap_max)."""
        ct_big = ([v % Q_BIG_WIDE16 for v in ct[0]],
                  [v % Q_BIG_WIDE16 for v in ct[1]])
        c_low, c_high, q1 = self.coeff_to_slot(ct_big,
                                               Q_BIG_WIDE16)
        low_vals = self.decrypt(c_low, q1)
        high_vals = self.decrypt(c_high, q1)
        wraps = []
        for v in list(low_vals) + list(high_vals):
            wraps.append(round(v.real))
        e_low, q2 = self._eval_sine_wide16(c_low, q1)
        e_high, _ = self._eval_sine_wide16(c_high, q1)
        out, q3 = self.slot_to_coeff(e_low, e_high, q2)
        return out, q3, min(wraps), max(wraps)


def _evalmod_fit_error_wide16(deg):
    """Plaintext composed-EvalMod fit error at [-16, 16]
    for a sine Chebyshev degree ``deg``: Clenshaw sine
    plus the degree-9 arcsin Taylor, on v = K + true
    with |true| <= 0.05, K in [-16, 16] - the same grid
    Round 153 used at [-8, 8]."""
    c_sin = _cheb_fit(lambda x: math.sin(2 * math.pi * x),
                      RANGE_WIDE16, deg)
    _, mono_arc = _sine_evalmod_coefficients()
    fit_err = 0.0
    for K in range(-int(RANGE_WIDE16), int(RANGE_WIDE16) + 1):
        for i in range(21):
            v = K - 0.05 + 0.1 * i / 20
            f = _eval_poly(mono_arc,
                           _clenshaw_eval(c_sin, v,
                                          RANGE_WIDE16))
            fit_err = max(fit_err, abs(f - (v - round(v))))
    return fit_err


def _instrumented_bootstrap16(ck, ct, q_in, expected_vec,
                              label):
    """The Round 154 instrumented bootstrap, with the
    [-16, 16] EvalMod: decrypt-and-measure after each
    stage (diagnostic only; the bootstrap computation
    itself is fully homomorphic). Returns
    (report, out_ct, q_out)."""
    r = {"label": label, "input_modulus_bits": q_in.bit_length()}
    want = [complex(v, 0) for v in expected_vec]
    t0 = time.time()
    # Stage 0: the input ciphertext itself.
    dec0 = ck.decrypt(ct, q_in)
    r["stage0_input_max_error"] = max(
        abs(g - w) for g, w in zip(dec0, want))
    r["stage0_input_max_abs_slot"] = max(abs(v) for v in dec0)
    # Stage 1: ModRaise (exact lift of the components).
    ct_big = ([v % Q_BIG_WIDE16 for v in ct[0]],
              [v % Q_BIG_WIDE16 for v in ct[1]])
    P = _padd(ct_big[1], _pmul(ct_big[0], ck.s, Q_BIG_WIDE16),
              Q_BIG_WIDE16)
    Pc = [_center(v, Q_BIG_WIDE16) for v in P]
    r["stage1_modraise_max_abs_coeff"] = float(
        max(abs(v) for v in Pc))
    r["stage1_modraise_max_abs_coeff_over_q_in"] = (
        max(abs(v) for v in Pc) / q_in)
    dec_big = ck.decrypt(ct_big, Q_BIG_WIDE16)
    r["stage1_modraise_max_abs_slot"] = max(
        abs(v) for v in dec_big)
    # Stage 2a: _re_im (conjugation + halving).
    re_ct, im_ct, q2 = ck._re_im(ct_big, Q_BIG_WIDE16)
    dec_re = ck.decrypt(re_ct, q2)
    dec_im = ck.decrypt(im_ct, q2)
    r["stage2a_re_im_max_abs_slot"] = max(
        max(abs(v) for v in dec_re),
        max(abs(v) for v in dec_im))
    err_re = max(
        max(abs(g - complex(v.real, 0))
            for g, v in zip(dec_re, dec_big)),
        max(abs(g - complex(v.imag, 0))
            for g, v in zip(dec_im, dec_big)))
    r["stage2a_re_im_max_rel_error"] = (
        err_re / r["stage2a_re_im_max_abs_slot"])
    # Stage 2b: the four linmaps (Galois + plaintext maps).
    a1, q3 = ck.linmap(re_ct, L1_RE, q2)
    a2, _ = ck.linmap(im_ct, L1_IM, q2)
    b1, _ = ck.linmap(re_ct, L2_RE, q2)
    b2, _ = ck.linmap(im_ct, L2_IM, q2)
    exp = [_linmap_plain(L1_RE, dec_re),
           _linmap_plain(L1_IM, dec_im),
           _linmap_plain(L2_RE, dec_re),
           _linmap_plain(L2_IM, dec_im)]
    got = [ck.decrypt(a1, q3), ck.decrypt(a2, q3),
           ck.decrypt(b1, q3), ck.decrypt(b2, q3)]
    err_lm = max(max(abs(g - w) for g, w in zip(gg, ee))
                 for gg, ee in zip(got, exp))
    scale_lm = max(max(abs(v) for v in gg) for gg in got)
    r["stage2b_linmap_max_rel_error"] = err_lm / scale_lm
    # Stage 2c: CoeffToSlot sums - the coefficient halves.
    c_low = ck.add(a1, a2, q3)
    c_high = ck.add(b1, b2, q3)
    low_vals = ck.decrypt(c_low, q3)
    high_vals = ck.decrypt(c_high, q3)
    r["stage2c_coefftoslot_max_abs_slot"] = max(
        max(abs(v) for v in low_vals),
        max(abs(v) for v in high_vals))
    wraps = [round(v.real)
             for v in list(low_vals) + list(high_vals)]
    r["stage2c_coefftoslot_wrap_range"] = [float(min(wraps)),
                                            float(max(wraps))]
    r["stage2c_coefftoslot_over_evalmod_range"] = (
        r["stage2c_coefftoslot_max_abs_slot"] / RANGE_WIDE16)
    exp_low = [complex(Pc[k] / DELTA, 0) for k in range(NSLOT)]
    exp_high = [complex(Pc[NSLOT + k] / DELTA, 0)
                for k in range(NSLOT)]
    err_c2s = max(
        max(abs(g - w) for g, w in zip(low_vals, exp_low)),
        max(abs(g - w) for g, w in zip(high_vals, exp_high)))
    r["stage2c_coefftoslot_max_rel_error_vs_coeffs"] = (
        err_c2s / r["stage2c_coefftoslot_max_abs_slot"])
    # Stage 3: EvalMod (sine + arcsin) at [-16, 16].
    e_low, q4 = ck._eval_sine_wide16(c_low, q3)
    e_high, _ = ck._eval_sine_wide16(c_high, q3)
    el = ck.decrypt(e_low, q4)
    eh = ck.decrypt(e_high, q4)
    r["stage3_evalmod_max_abs_slot"] = max(
        max(abs(v) for v in el), max(abs(v) for v in eh))
    r["stage3_evalmod_amplification"] = (
        r["stage3_evalmod_max_abs_slot"]
        / r["stage2c_coefftoslot_max_abs_slot"])
    exp_el = [complex(v.real - round(v.real), 0)
              for v in low_vals]
    exp_eh = [complex(v.real - round(v.real), 0)
              for v in high_vals]
    r["stage3_evalmod_max_error"] = max(
        max(abs(g - w) for g, w in zip(el, exp_el)),
        max(abs(g - w) for g, w in zip(eh, exp_eh)))
    # Stage 4: SlotToCoeff.
    out, q5 = ck.slot_to_coeff(e_low, e_high, q4)
    got = ck.decrypt(out, q5)
    r["stage4_output_max_error"] = max(
        abs(g - w) for g, w in zip(got, want))
    r["stage4_output_max_abs_slot"] = max(abs(v) for v in got)
    r["output_modulus_bits"] = q5.bit_length()
    r["seconds"] = round(time.time() - t0, 1)
    return r, out, q5


def ckks_quadruple_bootstrap_demo() -> dict:
    t0 = time.time()
    ck = CKKSWide16EvalMod(seed=SEED, qmax=Q_BIG_WIDE16)
    x = [0.5, -0.25, 0.4, 0.1]
    xc = [complex(v, 0) for v in x]
    x4 = [v ** 4 for v in x]
    x8 = [v ** 8 for v in x]
    x16 = [v ** 16 for v in x]
    want4 = [complex(v, 0) for v in x4]
    want8 = [complex(v, 0) for v in x8]
    want16 = [complex(v, 0) for v in x16]

    # EvalMod degree sweep at [-16, 16] (plaintext).
    sweep = {deg: _evalmod_fit_error_wide16(deg)
             for deg in SWEEP_DEGREES}
    fit_err = sweep[DEGREE_WIDE16]

    # Fresh exhausted x^4.
    ct = ck.encrypt(xc, q=Q_START)
    sq, q = ck.multiply(ct, ct, Q_START)
    sq2, q2 = ck.multiply(sq, sq, q)
    assert q2 == DELTA, "modulus should be exhausted"

    # Bootstrap 1 (plain wide-16 bootstrap on the fresh
    # exhausted x^4; no exhaustion needed before it).
    t1 = time.time()
    out1, q3, w1min, w1max = ck.bootstrap_wide16(sq2, q2)
    first_seconds = round(time.time() - t1, 1)
    err4_first = max(abs(g - w)
                     for g, w in zip(ck.decrypt(out1, q3), want4))
    sq3, q4 = ck.multiply(out1, out1, q3)
    err8_first = max(abs(g - w)
                     for g, w in zip(ck.decrypt(sq3, q4), want8))

    # Bootstraps 2, 3 and 4: exhaust to DELTA, then
    # bootstrap with per-stage instrumentation.
    errs4 = [err4_first]
    errs8 = [err8_first]
    wraps = [[w1min, w1max]]
    mods = [q3.bit_length()]
    seconds = [first_seconds]
    exhaust_secs = []
    exhaust_mults = []
    exhaust_added = []
    instruments = []
    cur_ct, cur_q = out1, q3
    for n in (2, 3, 4):
        t1 = time.time()
        ex_ct, ex_q, n_mul = _exhaust_by_one(ck, cur_ct, cur_q)
        ex_seconds = round(time.time() - t1, 1)
        err4_ex = max(
            abs(g - w)
            for g, w in zip(ck.decrypt(ex_ct, ex_q), want4))
        fix, out_n, q_n = _instrumented_bootstrap16(
            ck, ex_ct, ex_q, x4,
            f"bootstrap {n} after exhaustion to DELTA")
        err4_n = fix["stage4_output_max_error"]
        wmin, wmax = fix["stage2c_coefftoslot_wrap_range"]
        sqn, qn = ck.multiply(out_n, out_n, q_n)
        err8_n = max(abs(g - w)
                     for g, w in zip(ck.decrypt(sqn, qn), want8))
        exhaust_secs.append(ex_seconds)
        exhaust_mults.append(n_mul)
        exhaust_added.append(err4_ex - errs4[-1])
        instruments.append(fix)
        errs4.append(err4_n)
        errs8.append(err8_n)
        wraps.append([wmin, wmax])
        mods.append(q_n.bit_length())
        seconds.append(fix["seconds"])
        cur_ct, cur_q = out_n, q_n

    # Continuity checks after the fourth bootstrap.
    sq5, q10 = ck.multiply(cur_ct, cur_ct, cur_q)
    err8_fourth = max(abs(g - w)
                      for g, w in zip(ck.decrypt(sq5, q10), want8))
    sq6, q11 = ck.multiply(sq5, sq5, q10)
    err16_fourth = max(abs(g - w)
                       for g, w in zip(ck.decrypt(sq6, q11),
                                       want16))

    return {
        "slots": NSLOT,
        "scale_bits": 20,
        "seed": SEED,
        "bootstrap_modulus_bits": Q_BIG_WIDE16.bit_length(),
        "evalmod_range": RANGE_WIDE16,
        "evalmod_sine_degree": DEGREE_WIDE16,
        "evalmod_arcsin_degree": ARCSIN_DEGREE,
        "evalmod_levels": 1 + (DEGREE_WIDE16 + 2) + ARCSIN_DEGREE,
        "evalmod_degree_sweep_at_minus16_16": sweep,
        "evalmod_fit_max_error": fit_err,
        "input": x,
        # Bootstrap 1.
        "first_bootstrap_seconds": seconds[0],
        "first_bootstrap_wrap_range": wraps[0],
        "modulus_after_first_bootstrap_bits": mods[0],
        "x4_after_first_bootstrap_max_error": errs4[0],
        "x8_after_first_bootstrap_max_error": errs8[0],
        # Bootstrap 2.
        "exhaustion_before_second_bootstrap_multiplies":
            exhaust_mults[0],
        "exhaustion_before_second_bootstrap_seconds":
            exhaust_secs[0],
        "exhaustion_before_second_bootstrap_added_error":
            exhaust_added[0],
        "second_bootstrap": instruments[0],
        "second_bootstrap_wrap_range": wraps[1],
        "second_bootstrap_seconds": seconds[1],
        "modulus_after_second_bootstrap_bits": mods[1],
        "x4_after_second_bootstrap_max_error": errs4[1],
        "x8_after_second_bootstrap_max_error": errs8[1],
        # Bootstrap 3.
        "exhaustion_before_third_bootstrap_multiplies":
            exhaust_mults[1],
        "exhaustion_before_third_bootstrap_seconds":
            exhaust_secs[1],
        "exhaustion_before_third_bootstrap_added_error":
            exhaust_added[1],
        "third_bootstrap": instruments[1],
        "third_bootstrap_wrap_range": wraps[2],
        "third_bootstrap_seconds": seconds[2],
        "modulus_after_third_bootstrap_bits": mods[2],
        "x4_after_third_bootstrap_max_error": errs4[2],
        "x8_after_third_bootstrap_max_error": errs8[2],
        # Bootstrap 4.
        "exhaustion_before_fourth_bootstrap_multiplies":
            exhaust_mults[2],
        "exhaustion_before_fourth_bootstrap_seconds":
            exhaust_secs[2],
        "exhaustion_before_fourth_bootstrap_added_error":
            exhaust_added[2],
        "fourth_bootstrap": instruments[2],
        "fourth_bootstrap_wrap_range": wraps[3],
        "fourth_bootstrap_seconds": seconds[3],
        "modulus_after_fourth_bootstrap_bits": mods[3],
        "x4_after_fourth_bootstrap_max_error": errs4[3],
        "x8_after_fourth_bootstrap_max_error": errs8[3],
        "x4_after_fourth_bootstrap_exceeds_0.1":
            errs4[3] >= 0.1,
        "x4_error_growth_per_bootstrap": [
            errs4[i + 1] - errs4[i] for i in range(3)],
        # Continuity checks after the fourth bootstrap.
        "x8_after_fourth_bootstrap_via_resquare_max_error":
            err8_fourth,
        "x16_after_fourth_bootstrap_max_error": err16_fourth,
        "quadruple_bootstrap_works": (
            errs4[3] < 0.1 and errs8[3] < 0.01
            and wraps[3][0] >= -RANGE_WIDE16
            and wraps[3][1] <= RANGE_WIDE16),
        "total_seconds": round(time.time() - t0, 1),
    }
