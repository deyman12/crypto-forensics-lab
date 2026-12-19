"""CKKS finer-grained levels + five-bootstrap refresh budget
(Round 157).

Round 156 widened the EvalMod to [-16, 16] (degree-141
sine, fit error 9.4e-09) and left one open follow-up:
the widening buys headroom, not a shorter path, because
the toy exhausts in 20-bit levels, so no reachable level
lands inside the extra headroom. This module tries the
follow-up - finer-grained levels - and measures what
actually happens, including where it fails.

The level size in this toy is the scale: every rescale
divides by DELTA, so a level is log2(DELTA) bits, and
the reachable input moduli for a bootstrap are DELTA,
DELTA * 2**L, DELTA * 2**(2L), ... with L = log2(DELTA).
The CoeffToSlot wraps scale as 3 * q_in / DELTA, so
bootstrapping one level above DELTA gives wraps up to
3 * 2**L, and [-16, 16] tolerates that only for
2**L <= 16/3, i.e. L <= 2 bits. The measured band table
is:

    level bits L   first level above DELTA   wrap bound 3*2**L   in [-16, 16]?
    20             DELTA * 2**20             3145728             no
    10             DELTA * 2**10             3072                no
     5             DELTA * 2**5              96                  no
     2             DELTA * 2**2              12                  YES

So the 10-bit and 5-bit levels the follow-up suggested
do NOT put a reachable level in the band - only 2-bit
levels do. That arithmetic is the first finding, and it
is measured again below at the ciphertext level.

The second finding is the noise price of finer levels.
The bootstrap's noise is dominated by key-switch noise,
about 120 * sqrt(nlimb) coefficient units per switch
at scale DELTA, i.e. slot noise of order
sqrt(8) * 120 * sqrt(nlimb) / DELTA per key-switch,
and the bootstrap does ~19 of them. Shrinking DELTA
from 2**20 to 2**10 multiplies that noise by ~1000
while the modulus only halves, so the 10-bit bootstrap
is destroyed before EvalMod even runs: the CoeffToSlot
stage-2a/2b/2c relative errors are 0.86, 1.01 and 1.00
(the linmap outputs bear no relation to their plaintext
predictions), the CoeffToSlot slots carry noise of order
+-17 (max abs slot 16.2), the wrap diagnostic itself
reads [-16, 13] instead of [0, 3], the degree-141 sine
then amplifies its input by 1.0e44 (EvalMod output max
slot 1.7e45), and the bootstrapped x^4 decrypts with
max error 1.47e42. The five-bootstrap sequence at
10-bit levels therefore crosses the 0.1 usable line at
the first bootstrap and never comes back: x^4 errors
1.47e42, 9.66e41, 1.63e42, 2.09e42, 2.34e42, with x^8
after the fifth at 2.23e39 - the refresh budget at fine
levels is zero, and the increments are not even
monotone, they are garbage magnitudes. The per-bootstrap
times and the total modulus are also measured: the
10-bit bootstrap modulus is 2**1700 (155 levels x 10
bits + a 15-level remainder), about half the 20-bit
2**3400, and each 10-bit bootstrap took 11.4-14.6 s
in the demo run (the 20-bit band bootstrap took
52.3 s; an earlier 20-bit control run under heavier
contention took 99.4 s against Round 156's ~23-27 s
quiet, so wall times here carry a contention caveat -
see the demo result).

The third finding is the band itself, shown two ways.
At 2-bit levels (DELTA = 4) a bootstrap at q_in = 16,
one level above DELTA, has true wraps bounded by 12
from the exact integer ModRaise polynomial (stage-1
ratio exactly 3.0) - inside [-16, 16] - but the
ciphertext is already destroyed before the bootstrap:
the pre-bootstrap x^4 error is 4.40 (one multiply at
DELTA = 4 adds slot noise of order 50), the
decrypted-slot wrap range reads [-151, 305] because
the CoeffToSlot diagnostic is drowned, and the band
bootstrap's output decrypts with max error 2260. The
5-bit level sits between the two failures: pre-bootstrap
x^4 error 1.38, wraps [-203, 79], bootstrapped x^4
error 1.41e21. The band is reachable by rescale levels
only where the toy cannot carry a message. The working
band bootstrap instead uses a different exhaustion
step: a 20-bit ciphertext honestly produced at
q_in = 2**22 (encrypt at 2**62, square twice),
bootstrapped directly with the [-16, 16] EvalMod. Its
true wraps are bounded by 12 (stage-1 ratio exactly
3.0), the decrypted wrap range is [-4, 12], inside
[-16, 16], and the bootstrapped x^4 decrypts with max
error 0.0356 with x^8 after it at 0.00329 - the
headroom is real and usable, just not through finer
rescale levels. The full demo runs in about 120 s.

Honest limits, disclosed. Every number below is one
seed (151) and one input, x = [0.5, -0.25, 0.4, 0.1];
the per-bootstrap x^4 increments are noisy per-seed
measurements, not a clean additive constant - Round
156 already showed increments of +0.0136, +0.0225 and
+0.0034 at 20-bit levels. The EvalMod fit error
(9.4e-09 at degree 141) is a plaintext fit on the
sine+arcsin composition; the encrypted EvalMod at
fine DELTA is dominated by key-switch and rescale
noise orders of magnitude above the fit. The 20-bit
four-bootstrap budget (0.0239 -> 0.0375 -> 0.0600 ->
0.0635) is Round 156's, not re-run here; this module
re-runs only one 20-bit bootstrap, at q_in = 2**22.
Timings were measured while sibling Round 157 jobs
(a flagship re-test, a class-number test, a SeaSign
run and a TFHE run) shared the machine, so the
per-bootstrap seconds are wall times under contention,
not quiet-machine timings. Finer levels are implemented
by re-pointing the call-time DELTA global in the five
underlying modules and passing the scale explicitly to
every decrypt (decrypt/decode_c bind scale=DELTA as a
def-time default, so the global alone does not move
them); no underlying module is edited.
"""
import time

import platforms.signature_forensics.ckks_bootstrapping as _cb
import platforms.signature_forensics.ckks_bootstrapping_sine as _cbs
import platforms.signature_forensics.ckks_wide_evalmod as _cwe
import platforms.signature_forensics.round_154.ckks_double_bootstrap_rootcause as _cdb
import platforms.signature_forensics.ckks_quadruple_bootstrap as _cq
from platforms.signature_forensics.ckks_bootstrapping import (
    L1_IM, L1_RE, L2_IM, L2_RE, NSLOT, Q_START, _center, _padd,
    _pmul)
from platforms.signature_forensics.round_154.ckks_double_bootstrap_rootcause import (
    _linmap_plain)
from platforms.signature_forensics.ckks_quadruple_bootstrap import (
    CKKSWide16EvalMod, _evalmod_fit_error_wide16)

SEED = 151
RANGE_WIDE16 = 16.0
DEGREE_WIDE16 = 141
ARCSIN_DEGREE = 9
# Degrees swept at [-16, 16] in the demo, the way Round 156
# swept them.
SWEEP_DEGREES = (71, 91, 101, 111, 121, 131, 141, 151, 161)
# Bootstrap modulus per level size: 155 consumed levels
# plus a 15-level remainder, the remainder being exactly
# the 14 levels the next exhaustion consumes plus one
# spare - the Round 156 accounting, scaled to the level
# size. Measured: 20-bit 2**3400 -> out 2**300, 10-bit
# 2**1700 -> out 2**150, i.e. 155 levels consumed in
# both cases.
Q_BIG = {20: 1 << 3400, 10: 1 << 1700, 5: 1 << 850, 2: 1 << 340}
X = [0.5, -0.25, 0.4, 0.1]
X4 = [v ** 4 for v in X]
X8 = [v ** 8 for v in X]


def _set_delta(delta):
    """Point every underlying module's call-time DELTA
    global at ``delta``. ``decrypt``/``decode_c`` bind
    scale=DELTA as a def-time default, so callers in
    this module always pass the scale explicitly and
    never rely on the default."""
    _cb.DELTA = delta
    _cbs.DELTA = delta
    _cwe.DELTA = delta
    _cdb.DELTA = delta
    _cq.DELTA = delta


class CKKSFineLevels(CKKSWide16EvalMod):
    """Round 156 class with an explicit bootstrap modulus
    and scale, so one demo can run 20/10/5/2-bit levels
    in a single process by re-pointing DELTA first."""

    def __init__(self, seed, qbig, delta):
        super().__init__(seed=seed, qmax=qbig)
        self.qbig = qbig
        self.delta = delta

    def bootstrap_fine(self, ct, q_small):
        """Refresh with the R = 16 EvalMod at this
        instance's modulus. Returns (refreshed_ct,
        modulus, wrap_min, wrap_max) with the wraps
        read off the decrypted CoeffToSlot slots - a
        diagnostic only."""
        ct_big = ([v % self.qbig for v in ct[0]],
                  [v % self.qbig for v in ct[1]])
        c_low, c_high, q1 = self.coeff_to_slot(ct_big,
                                               self.qbig)
        low_vals = self.decrypt(c_low, q1, self.delta)
        high_vals = self.decrypt(c_high, q1, self.delta)
        wraps = []
        for v in list(low_vals) + list(high_vals):
            wraps.append(round(v.real))
        e_low, q2 = self._eval_sine_wide16(c_low, q1)
        e_high, _ = self._eval_sine_wide16(c_high, q1)
        out, q3 = self.slot_to_coeff(e_low, e_high, q2)
        return out, q3, min(wraps), max(wraps)


def _exhaust(ck, ct, q, target):
    """Consume levels honestly: multiply by an encryption
    of 1 until the modulus is ``target``. Returns
    (ct, q, n_multiplies)."""
    n = 0
    while q != target:
        one = ck.encrypt([1.0 + 0j] * NSLOT, q=q)
        ct, q = ck.multiply(ct, one, q)
        n += 1
        if n > 60:
            raise RuntimeError("exhaustion did not converge")
    return ct, q, n


def _fresh_x4(ck, delta, q_enc=None):
    """Encrypt x, square twice to x^4, exhaust to
    ``delta``. Returns (ct, q, pre_error, n_exhaust)."""
    q_enc = q_enc or Q_START
    xc = [complex(v, 0) for v in X]
    want4 = [complex(v, 0) for v in X4]
    ct = ck.encrypt(xc, q=q_enc)
    sq, q = ck.multiply(ct, ct, q_enc)
    sq2, q2 = ck.multiply(sq, sq, q)
    ct, q2, n = _exhaust(ck, sq2, q2, delta)
    pre = ck.decrypt(ct, q2, delta)
    pre_err = max(abs(g - w) for g, w in zip(pre, want4))
    return ct, q2, pre_err, n


def _instrumented_bootstrap_fine(ck, ct, q_in, expected_vec,
                                  label, delta):
    """The Round 156 instrumented bootstrap, with this
    module's explicit modulus and scale: decrypt-and-
    measure after each stage (diagnostic only; the
    bootstrap computation itself is fully homomorphic).
    Returns (report, out_ct, q_out). The stage-1
    ModRaise ratio is the exact integer wrap bound:
    wraps are at most (max|P| / q_in) * (q_in / delta)."""
    r = {"label": label, "input_modulus_bits": q_in.bit_length()}
    want = [complex(v, 0) for v in expected_vec]
    t0 = time.time()
    # Stage 0: the input ciphertext itself.
    dec0 = ck.decrypt(ct, q_in, delta)
    r["stage0_input_max_error"] = max(
        abs(g - w) for g, w in zip(dec0, want))
    r["stage0_input_max_abs_slot"] = max(abs(v) for v in dec0)
    # Stage 1: ModRaise (exact lift of the components).
    ct_big = ([v % ck.qbig for v in ct[0]],
              [v % ck.qbig for v in ct[1]])
    P = _padd(ct_big[1], _pmul(ct_big[0], ck.s, ck.qbig),
              ck.qbig)
    Pc = [_center(v, ck.qbig) for v in P]
    r["stage1_modraise_max_abs_coeff"] = float(
        max(abs(v) for v in Pc))
    r["stage1_modraise_max_abs_coeff_over_q_in"] = (
        max(abs(v) for v in Pc) / q_in)
    r["stage1_true_wrap_bound"] = (
        r["stage1_modraise_max_abs_coeff_over_q_in"]
        * q_in / delta)
    dec_big = ck.decrypt(ct_big, ck.qbig, delta)
    r["stage1_modraise_max_abs_slot"] = max(
        abs(v) for v in dec_big)
    # Stage 2a: _re_im (conjugation + halving).
    re_ct, im_ct, q2 = ck._re_im(ct_big, ck.qbig)
    dec_re = ck.decrypt(re_ct, q2, delta)
    dec_im = ck.decrypt(im_ct, q2, delta)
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
    got = [ck.decrypt(a1, q3, delta), ck.decrypt(a2, q3, delta),
           ck.decrypt(b1, q3, delta), ck.decrypt(b2, q3, delta)]
    err_lm = max(max(abs(g - w) for g, w in zip(gg, ee))
                 for gg, ee in zip(got, exp))
    scale_lm = max(max(abs(v) for v in gg) for gg in got)
    r["stage2b_linmap_max_rel_error"] = err_lm / scale_lm
    # Stage 2c: CoeffToSlot sums - the coefficient halves.
    c_low = ck.add(a1, a2, q3)
    c_high = ck.add(b1, b2, q3)
    low_vals = ck.decrypt(c_low, q3, delta)
    high_vals = ck.decrypt(c_high, q3, delta)
    r["stage2c_coefftoslot_max_abs_slot"] = max(
        max(abs(v) for v in low_vals),
        max(abs(v) for v in high_vals))
    wraps = [round(v.real)
             for v in list(low_vals) + list(high_vals)]
    r["stage2c_coefftoslot_wrap_range"] = [float(min(wraps)),
                                            float(max(wraps))]
    r["stage2c_coefftoslot_over_evalmod_range"] = (
        r["stage2c_coefftoslot_max_abs_slot"] / RANGE_WIDE16)
    exp_low = [complex(Pc[k] / delta, 0) for k in range(NSLOT)]
    exp_high = [complex(Pc[NSLOT + k] / delta, 0)
                for k in range(NSLOT)]
    err_c2s = max(
        max(abs(g - w) for g, w in zip(low_vals, exp_low)),
        max(abs(g - w) for g, w in zip(high_vals, exp_high)))
    r["stage2c_coefftoslot_max_rel_error_vs_coeffs"] = (
        err_c2s / r["stage2c_coefftoslot_max_abs_slot"])
    # Stage 3: EvalMod (sine + arcsin) at [-16, 16].
    e_low, q4 = ck._eval_sine_wide16(c_low, q3)
    e_high, _ = ck._eval_sine_wide16(c_high, q3)
    el = ck.decrypt(e_low, q4, delta)
    eh = ck.decrypt(e_high, q4, delta)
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
    got = ck.decrypt(out, q5, delta)
    r["stage4_output_max_error"] = max(
        abs(g - w) for g, w in zip(got, want))
    r["stage4_output_max_abs_slot"] = max(abs(v) for v in got)
    r["output_modulus_bits"] = q5.bit_length()
    r["seconds"] = round(time.time() - t0, 1)
    return r, out, q5


def ckks_fine_levels_demo() -> dict:
    t0 = time.time()
    want4 = [complex(v, 0) for v in X4]
    want8 = [complex(v, 0) for v in X8]

    # EvalMod degree sweep at [-16, 16] (plaintext, the
    # Round 156 sweep repeated for this setup).
    sweep = {deg: _evalmod_fit_error_wide16(deg)
             for deg in SWEEP_DEGREES}
    fit_err = sweep[DEGREE_WIDE16]

    # Band arithmetic: first rescale level above DELTA
    # and its wrap bound, per level size.
    band_table = {}
    for bits in (20, 10, 5, 2):
        wrap_bound = 3 * (2 ** bits)
        band_table[bits] = {
            "level_bits": bits,
            "first_level_above_delta_q_in_over_delta":
                2 ** bits,
            "wrap_bound_first_level_above_delta": wrap_bound,
            "first_level_in_evalmod_range_minus16_16":
                wrap_bound <= RANGE_WIDE16,
        }

    # ---- 10-bit levels: five sequential bootstraps. ----
    delta10 = 1 << 10
    _set_delta(delta10)
    ck10 = CKKSFineLevels(seed=SEED, qbig=Q_BIG[10],
                          delta=delta10)
    ct, q, pre10, n_ex0 = _fresh_x4(ck10, delta10)
    errs4 = []
    errs8 = []
    wraps10 = []
    mods10 = []
    seconds10 = []
    instruments10 = []
    cur_ct, cur_q = ct, q
    for n in (1, 2, 3, 4, 5):
        if n == 1:
            fix, out_n, q_n = _instrumented_bootstrap_fine(
                ck10, cur_ct, cur_q, X4,
                "10-bit bootstrap 1 (instrumented)", delta10)
            instruments10.append(fix)
            err4_n = fix["stage4_output_max_error"]
            wmin, wmax = fix["stage2c_coefftoslot_wrap_range"]
            seconds10.append(fix["seconds"])
        else:
            t1 = time.time()
            ex_ct, ex_q, n_mul = _exhaust(ck10, cur_ct, cur_q,
                                          delta10)
            out_n, q_n, wmin, wmax = ck10.bootstrap_fine(
                ex_ct, ex_q)
            seconds10.append(round(time.time() - t1, 1))
            err4_n = max(
                abs(g - w)
                for g, w in zip(ck10.decrypt(out_n, q_n, delta10),
                                want4))
        sqn, qn = ck10.multiply(out_n, out_n, q_n)
        err8_n = max(abs(g - w)
                     for g, w in zip(
                         ck10.decrypt(sqn, qn, delta10), want8))
        errs4.append(err4_n)
        errs8.append(err8_n)
        wraps10.append([wmin, wmax])
        mods10.append(q_n.bit_length())
        cur_ct, cur_q = out_n, q_n
    # x^8 after the fifth bootstrap (fresh square).
    sq5, q10b = ck10.multiply(cur_ct, cur_ct, cur_q)
    err8_fifth = max(abs(g - w)
                     for g, w in zip(
                         ck10.decrypt(sq5, q10b, delta10), want8))

    # ---- 5-bit levels: one bootstrap. ----
    delta5 = 1 << 5
    _set_delta(delta5)
    ck5 = CKKSFineLevels(seed=SEED, qbig=Q_BIG[5], delta=delta5)
    ct5, q5in, pre5, n_ex5 = _fresh_x4(ck5, delta5)
    t1 = time.time()
    out5, q5out, w5min, w5max = ck5.bootstrap_fine(ct5, q5in)
    secs5 = round(time.time() - t1, 1)
    err4_5 = max(abs(g - w)
                 for g, w in zip(ck5.decrypt(out5, q5out, delta5),
                                 want4))

    # ---- 2-bit levels: the band bootstrap. ----
    # q_in = 4 * DELTA = 16, one level above DELTA, so
    # the true wraps are bounded by 12 - inside [-16, 16].
    delta2 = 1 << 2
    _set_delta(delta2)
    ck2 = CKKSFineLevels(seed=SEED, qbig=Q_BIG[2], delta=delta2)
    xc = [complex(v, 0) for v in X]
    ct2 = ck2.encrypt(xc, q=Q_START)
    sq, q = ck2.multiply(ct2, ct2, Q_START)
    sq2, q2 = ck2.multiply(sq, sq, q)
    band_ct, band_q, n_band = _exhaust(ck2, sq2, q2, 16)
    assert band_q == 16, "band input modulus should be 16"
    pre2 = ck2.decrypt(band_ct, band_q, delta2)
    pre_err2 = max(abs(g - w)
                   for g, w in zip(pre2, want4))
    fix2, out2, q2out = _instrumented_bootstrap_fine(
        ck2, band_ct, band_q, X4,
        "2-bit band bootstrap at q_in = 16", delta2)
    err4_2 = fix2["stage4_output_max_error"]
    w2min, w2max = fix2["stage2c_coefftoslot_wrap_range"]

    # ---- 20-bit levels: the working band bootstrap. ----
    # q_in = 2**22, honestly produced (encrypt at 2**62,
    # square twice), bootstrapped directly with the
    # [-16, 16] EvalMod - no exhaustion to DELTA.
    delta20 = 1 << 20
    _set_delta(delta20)
    ck20 = CKKSFineLevels(seed=SEED, qbig=Q_BIG[20],
                          delta=delta20)
    ct20 = ck20.encrypt(xc, q=1 << 62)
    sq, q = ck20.multiply(ct20, ct20, 1 << 62)
    sq2, q2 = ck20.multiply(sq, sq, q)
    assert q2 == (1 << 22), "band input modulus should be 2**22"
    pre20 = ck20.decrypt(sq2, q2, delta20)
    pre_err20 = max(abs(g - w)
                    for g, w in zip(pre20, want4))
    fix20, out20, q20out = _instrumented_bootstrap_fine(
        ck20, sq2, q2, X4,
        "20-bit band bootstrap at q_in = 2**22", delta20)
    err4_20 = fix20["stage4_output_max_error"]
    w20min, w20max = fix20["stage2c_coefftoslot_wrap_range"]
    sq20, q20b = ck20.multiply(out20, out20, q20out)
    err8_20 = max(abs(g - w)
                  for g, w in zip(ck20.decrypt(sq20, q20b, delta20),
                                  want8))

    return {
        "slots": NSLOT,
        "seed": SEED,
        "input": X,
        "evalmod_range": RANGE_WIDE16,
        "evalmod_sine_degree": DEGREE_WIDE16,
        "evalmod_arcsin_degree": ARCSIN_DEGREE,
        "evalmod_levels": 1 + (DEGREE_WIDE16 + 2) + ARCSIN_DEGREE,
        "evalmod_degree_sweep_at_minus16_16": sweep,
        "evalmod_fit_max_error": fit_err,
        "level_band_table": band_table,
        # 10-bit five-bootstrap sequence.
        "fine_10bit_scale_bits": 10,
        "fine_10bit_bootstrap_modulus_bits":
            Q_BIG[10].bit_length(),
        "fine_10bit_pre_bootstrap_x4_max_error": pre10,
        "fine_10bit_exhaustion_multiplies_to_first":
            n_ex0,
        "fine_10bit_first_bootstrap": instruments10[0],
        "fine_10bit_x4_error_after_each_bootstrap": errs4,
        "fine_10bit_x4_error_growth_per_bootstrap": [
            errs4[i + 1] - errs4[i] for i in range(4)],
        "fine_10bit_x8_error_after_each_bootstrap": errs8,
        "fine_10bit_wrap_range_after_each_bootstrap": wraps10,
        "fine_10bit_modulus_after_each_bootstrap_bits": mods10,
        "fine_10bit_seconds_per_bootstrap": seconds10,
        "fine_10bit_x8_after_fifth_bootstrap_max_error":
            err8_fifth,
        "fine_10bit_fifth_bootstrap_usable_x4_lt_0.1":
            errs4[4] < 0.1,
        "fine_10bit_five_bootstrap_works": (
            errs4[4] < 0.1 and err8_fifth < 0.01),
        # 5-bit single bootstrap.
        "fine_5bit_scale_bits": 5,
        "fine_5bit_bootstrap_modulus_bits":
            Q_BIG[5].bit_length(),
        "fine_5bit_pre_bootstrap_x4_max_error": pre5,
        "fine_5bit_exhaustion_multiplies": n_ex5,
        "fine_5bit_bootstrap_wrap_range": [w5min, w5max],
        "fine_5bit_bootstrap_seconds": secs5,
        "fine_5bit_modulus_after_bootstrap_bits":
            q5out.bit_length(),
        "fine_5bit_x4_after_bootstrap_max_error": err4_5,
        # 2-bit band bootstrap.
        "band_2bit_scale_bits": 2,
        "band_2bit_bootstrap_modulus_bits":
            Q_BIG[2].bit_length(),
        "band_2bit_q_in": band_q,
        "band_2bit_q_in_bits": band_q.bit_length(),
        "band_2bit_q_in_over_delta": band_q // delta2,
        "band_2bit_exhaustion_multiplies": n_band,
        "band_2bit_pre_bootstrap_x4_max_error": pre_err2,
        "band_2bit_bootstrap": fix2,
        "band_2bit_true_wrap_bound_from_modraise":
            fix2["stage1_true_wrap_bound"],
        "band_2bit_wrap_range_decrypted_slots": [w2min, w2max],
        "band_2bit_wrap_range_inside_minus16_16":
            w2min >= -RANGE_WIDE16 and w2max <= RANGE_WIDE16,
        "band_2bit_modulus_after_bootstrap_bits":
            q2out.bit_length(),
        "band_2bit_x4_after_bootstrap_max_error": err4_2,
        # 20-bit band bootstrap at q_in = 2**22.
        "band_20bit_scale_bits": 20,
        "band_20bit_bootstrap_modulus_bits":
            Q_BIG[20].bit_length(),
        "band_20bit_q_in": q2,
        "band_20bit_q_in_bits": q2.bit_length(),
        "band_20bit_q_in_over_delta": q2 // delta20,
        "band_20bit_pre_bootstrap_x4_max_error": pre_err20,
        "band_20bit_bootstrap": fix20,
        "band_20bit_true_wrap_bound_from_modraise":
            fix20["stage1_true_wrap_bound"],
        "band_20bit_wrap_range_decrypted_slots":
            [w20min, w20max],
        "band_20bit_wrap_range_inside_minus16_16":
            w20min >= -RANGE_WIDE16 and w20max <= RANGE_WIDE16,
        "band_20bit_modulus_after_bootstrap_bits":
            q20out.bit_length(),
        "band_20bit_x4_after_bootstrap_max_error": err4_20,
        "band_20bit_x8_after_bootstrap_max_error": err8_20,
        "band_20bit_bootstrap_works": (
            err4_20 < 0.1 and err8_20 < 0.01
            and w20min >= -RANGE_WIDE16
            and w20max <= RANGE_WIDE16),
        "total_seconds": round(time.time() - t0, 1),
    }
