"""CKKS band-bootstrap cascade: deeper circuits after the
Round 157 20-bit band bootstrap (Round 158).

Stage 1 reproduces the working band bootstrap exactly:
encrypt x at 2**62, square twice so the input modulus is
q_in = 2**22, bootstrap directly with the [-16, 16]
degree-141 EvalMod. Round 157 measured x^4 error 0.0356
after it, x^8 error 0.00329 after one more square, and
wrap range [-4, 12] - inside [-16, 16].

Stage 2 asks whether the refresh chains: square the
stage-1 output (x^4 -> x^8, circuit 2a) or square it
twice (x^4 -> x^16, circuit 2b) and run a second
bootstrap on the result. Two shapes of that second
bootstrap are measured, because they answer different
questions:

- Direct (the specified circuit, reported under the
  stage2a_/stage2b_ keys): bootstrap the squared output
  at whatever modulus it sits at - 2**280 for 2a,
  2**260 for 2b. The CoeffToSlot wraps scale as
  (q_in / DELTA) * w, so at q_in = 2**280 the wraps are
  of order 2**260 and far outside [-16, 16]; the
  EvalMod then returns garbage. This is the failure
  Round 153 already measured for a direct second
  bootstrap (wraps of order 2**250, error of order
  1e84) and it is reproduced here in the band regime
  rather than assumed.
- Chained (reported under the stage2a_chain_/stage2b_
  chain_ keys): the Round 154-156 exhaustion
  precondition - multiply by encryptions of 1 until the
  modulus is DELTA = 2**20, then bootstrap at q_in =
  DELTA, where the wraps are the small integers w
  themselves. This is the only reachable modulus at or
  below 2**22.4 from a 2**300 output under 20-bit
  levels, so it is the honest chained form of the
  second bootstrap. It measures the second question:
  even with a working refresh, does bootstrapping a
  small message (x^8 <= 0.0039, x^16 <= 1.5e-05)
  directly stay usable, given the bootstrap's absolute
  noise floor of order 0.02-0.06 per refresh?

Usability uses the Round 157 absolute thresholds:
x^8 error < 0.01 for circuit 2a, and the same absolute
bar < 0.01 for circuit 2b (stated explicitly, since
the x^16 signal itself is only 1.5e-05 at most - an
absolute error anywhere near 0.01 already drowns it
by three orders of magnitude).

Every number is one seed (151) and one input,
x = [0.5, -0.25, 0.4, 0.1]; the per-bootstrap errors
are noisy per-seed measurements, not guarantees.
Pure-float arithmetic; the demo runs in minutes.
"""
import time

from platforms.signature_forensics.ckks_fine_levels import (
    CKKSFineLevels, Q_BIG, RANGE_WIDE16, SEED, X, X4, X8,
    _exhaust, _instrumented_bootstrap_fine, _set_delta)

DELTA20 = 1 << 20
Q_IN_BAND = 1 << 22
Q_ENC = 1 << 62
X16 = [v ** 16 for v in X]
X8_MAX = max(abs(v) for v in X8)
X16_MAX = max(abs(v) for v in X16)
# Round 157 absolute usability thresholds.
USABLE_X8 = 0.01
USABLE_X16 = 0.01


def _max_err(dec, want):
    """Max absolute slot error of a decrypted vector."""
    return max(abs(g - w) for g, w in zip(dec, want))


def ckks_band_cascade_demo() -> dict:
    t0 = time.time()
    want4 = [complex(v, 0) for v in X4]
    want8 = [complex(v, 0) for v in X8]
    want16 = [complex(v, 0) for v in X16]
    xc = [complex(v, 0) for v in X]

    # ---- Stage 1: the Round 157 band bootstrap. ----
    _set_delta(DELTA20)
    ck = CKKSFineLevels(seed=SEED, qbig=Q_BIG[20],
                        delta=DELTA20)
    ct = ck.encrypt(xc, q=Q_ENC)
    sq, q = ck.multiply(ct, ct, Q_ENC)
    sq2, q2 = ck.multiply(sq, sq, q)
    assert q2 == Q_IN_BAND, "band input modulus should be 2**22"
    pre20 = _max_err(ck.decrypt(sq2, q2, DELTA20), want4)
    fix1, out1, q_out1 = _instrumented_bootstrap_fine(
        ck, sq2, q2, X4,
        "stage 1: 20-bit band bootstrap at q_in = 2**22",
        DELTA20)
    err4_s1 = fix1["stage4_output_max_error"]
    w1min, w1max = fix1["stage2c_coefftoslot_wrap_range"]
    # One square of the stage-1 output: x^4 -> x^8.
    sq8, q8 = ck.multiply(out1, out1, q_out1)
    err8_s1 = _max_err(ck.decrypt(sq8, q8, DELTA20), want8)
    # A second square: x^8 -> x^16 (pre-second-bootstrap
    # reference for circuit 2b).
    sq16, q16 = ck.multiply(sq8, sq8, q8)
    err16_pre = _max_err(ck.decrypt(sq16, q16, DELTA20),
                         want16)

    # ---- Stage 2a direct: bootstrap x^8 at 2**280. ----
    fix2a, out2a, q_out2a = _instrumented_bootstrap_fine(
        ck, sq8, q8, X8,
        "stage 2a direct: second bootstrap on x^8 at 2**280",
        DELTA20)
    err8_2a = fix2a["stage4_output_max_error"]
    w2a_min, w2a_max = fix2a["stage2c_coefftoslot_wrap_range"]

    # ---- Stage 2a chained: exhaust x^8 to DELTA, then
    # bootstrap at q_in = DELTA. ----
    t_ex = time.time()
    ex8, q_ex8, n_ex8 = _exhaust(ck, sq8, q8, DELTA20)
    ex8_seconds = round(time.time() - t_ex, 1)
    assert q_ex8 == DELTA20, "exhaustion should reach DELTA"
    err8_pre_chain = _max_err(ck.decrypt(ex8, q_ex8, DELTA20),
                              want8)
    fix2a_c, out2a_c, q_out2a_c = _instrumented_bootstrap_fine(
        ck, ex8, q_ex8, X8,
        "stage 2a chained: second bootstrap on x^8 at DELTA",
        DELTA20)
    err8_2a_c = fix2a_c["stage4_output_max_error"]
    w2a_c_min, w2a_c_max = fix2a_c["stage2c_coefftoslot_wrap_range"]

    # ---- Stage 2b direct: bootstrap x^16 at 2**260. ----
    fix2b, out2b, q_out2b = _instrumented_bootstrap_fine(
        ck, sq16, q16, X16,
        "stage 2b direct: second bootstrap on x^16 at 2**260",
        DELTA20)
    err16_2b = fix2b["stage4_output_max_error"]
    w2b_min, w2b_max = fix2b["stage2c_coefftoslot_wrap_range"]

    # ---- Stage 2b chained: exhaust x^16 to DELTA, then
    # bootstrap at q_in = DELTA. ----
    t_ex = time.time()
    ex16, q_ex16, n_ex16 = _exhaust(ck, sq16, q16, DELTA20)
    ex16_seconds = round(time.time() - t_ex, 1)
    assert q_ex16 == DELTA20, "exhaustion should reach DELTA"
    err16_pre_chain = _max_err(
        ck.decrypt(ex16, q_ex16, DELTA20), want16)
    fix2b_c, out2b_c, q_out2b_c = _instrumented_bootstrap_fine(
        ck, ex16, q_ex16, X16,
        "stage 2b chained: second bootstrap on x^16 at DELTA",
        DELTA20)
    err16_2b_c = fix2b_c["stage4_output_max_error"]
    w2b_c_min, w2b_c_max = fix2b_c["stage2c_coefftoslot_wrap_range"]

    usable_2a = err8_2a < USABLE_X8
    usable_2b = err16_2b < USABLE_X16
    usable_2a_c = err8_2a_c < USABLE_X8
    usable_2b_c = err16_2b_c < USABLE_X16

    conclusion = (
        "Stage 1 band bootstrap works (x^4 error %.4g, "
        "x^8 after one square %.4g, wraps [%g, %g]). "
        "Direct second bootstraps fail catastrophically: "
        "2a x^8 error %.4g with wraps [%g, %g], 2b x^16 "
        "error %.4g with wraps [%g, %g]. Chained second "
        "bootstraps (exhaust to DELTA first) run cleanly "
        "but the absolute bootstrap noise floor leaves "
        "2a x^8 error %.4g (usable: %s) and 2b x^16 error "
        "%.4g (usable: %s); the x^16 signal itself is at "
        "most %.4g, so the refresh noise exceeds it by a "
        "factor of about %.4g."
        % (err4_s1, err8_s1, w1min, w1max,
           err8_2a, w2a_min, w2a_max,
           err16_2b, w2b_min, w2b_max,
           err8_2a_c, usable_2a_c,
           err16_2b_c, usable_2b_c,
           X16_MAX, err16_2b_c / X16_MAX
           if err16_2b_c else float("inf")))

    return {
        "slots": 4,
        "seed": SEED,
        "input": X,
        "input_x4": X4,
        "input_x8": X8,
        "input_x16": X16,
        "scale_bits": 20,
        "bootstrap_modulus_bits": Q_BIG[20].bit_length(),
        "evalmod_range": RANGE_WIDE16,
        "evalmod_sine_degree": 141,
        "evalmod_arcsin_degree": 9,
        "x8_signal_max": X8_MAX,
        "x16_signal_max": X16_MAX,
        # Stage 1: the Round 157 band bootstrap.
        "band_20bit_q_in": Q_IN_BAND,
        "band_20bit_q_in_bits": Q_IN_BAND.bit_length(),
        "band_20bit_pre_bootstrap_x4_max_error": pre20,
        "band_20bit_stage1_bootstrap": fix1,
        "band_20bit_stage1_x4_error": err4_s1,
        "band_20bit_stage1_x8_error": err8_s1,
        "band_20bit_stage1_wrap_range": [w1min, w1max],
        "band_20bit_stage1_true_wrap_bound":
            fix1["stage1_true_wrap_bound"],
        "band_20bit_stage1_wrap_range_inside_minus16_16":
            w1min >= -RANGE_WIDE16 and w1max <= RANGE_WIDE16,
        "band_20bit_stage1_modulus_bits":
            q_out1.bit_length(),
        "band_20bit_stage1_seconds": fix1["seconds"],
        "band_20bit_stage1_works":
            err4_s1 < 0.1 and err8_s1 < 0.01
            and w1min >= -RANGE_WIDE16
            and w1max <= RANGE_WIDE16,
        # Stage 2a direct: square, bootstrap at 2**280.
        "stage2a_input_modulus_bits": q8.bit_length(),
        "stage2a_direct_bootstrap": fix2a,
        "stage2a_x8_error_after_second_bootstrap": err8_2a,
        "stage2a_wrap_range": [w2a_min, w2a_max],
        "stage2a_true_wrap_bound":
            fix2a["stage1_true_wrap_bound"],
        "stage2a_wrap_range_inside_minus16_16":
            w2a_min >= -RANGE_WIDE16
            and w2a_max <= RANGE_WIDE16,
        "stage2a_modulus_bits": q_out2a.bit_length(),
        "stage2a_seconds": fix2a["seconds"],
        "stage2a_usable": usable_2a,
        # Stage 2a chained: exhaust to DELTA, bootstrap.
        "stage2a_chain_exhaustion_multiplies": n_ex8,
        "stage2a_chain_exhaustion_seconds": ex8_seconds,
        "stage2a_chain_pre_bootstrap_x8_max_error":
            err8_pre_chain,
        "stage2a_chain_bootstrap": fix2a_c,
        "stage2a_chain_x8_error_after_second_bootstrap":
            err8_2a_c,
        "stage2a_chain_wrap_range": [w2a_c_min, w2a_c_max],
        "stage2a_chain_modulus_bits": q_out2a_c.bit_length(),
        "stage2a_chain_seconds": fix2a_c["seconds"],
        "stage2a_chain_usable": usable_2a_c,
        # Stage 2b direct: square twice, bootstrap 2**260.
        "stage2b_input_modulus_bits": q16.bit_length(),
        "stage2b_x16_error_before_second_bootstrap": err16_pre,
        "stage2b_direct_bootstrap": fix2b,
        "stage2b_x16_error_after_second_bootstrap": err16_2b,
        "stage2b_wrap_range": [w2b_min, w2b_max],
        "stage2b_true_wrap_bound":
            fix2b["stage1_true_wrap_bound"],
        "stage2b_wrap_range_inside_minus16_16":
            w2b_min >= -RANGE_WIDE16
            and w2b_max <= RANGE_WIDE16,
        "stage2b_modulus_bits": q_out2b.bit_length(),
        "stage2b_seconds": fix2b["seconds"],
        "stage2b_usable": usable_2b,
        # Stage 2b chained: exhaust to DELTA, bootstrap.
        "stage2b_chain_exhaustion_multiplies": n_ex16,
        "stage2b_chain_exhaustion_seconds": ex16_seconds,
        "stage2b_chain_pre_bootstrap_x16_max_error":
            err16_pre_chain,
        "stage2b_chain_bootstrap": fix2b_c,
        "stage2b_chain_x16_error_after_second_bootstrap":
            err16_2b_c,
        "stage2b_chain_wrap_range": [w2b_c_min, w2b_c_max],
        "stage2b_chain_modulus_bits": q_out2b_c.bit_length(),
        "stage2b_chain_seconds": fix2b_c["seconds"],
        "stage2b_chain_usable": usable_2b_c,
        # Error-growth accounting: the error after each
        # stage for each circuit, so the growth per
        # bootstrap is visible.
        "error_after_each_stage": {
            "x4_before_stage1_bootstrap": pre20,
            "x4_after_stage1_bootstrap": err4_s1,
            "x8_after_stage1_square": err8_s1,
            "x8_after_stage2a_direct_bootstrap": err8_2a,
            "x8_after_stage2a_chain_exhaustion":
                err8_pre_chain,
            "x8_after_stage2a_chain_bootstrap": err8_2a_c,
            "x16_after_stage1_two_squares": err16_pre,
            "x16_after_stage2b_direct_bootstrap": err16_2b,
            "x16_after_stage2b_chain_exhaustion":
                err16_pre_chain,
            "x16_after_stage2b_chain_bootstrap": err16_2b_c,
        },
        "conclusion": conclusion,
        "total_seconds": round(time.time() - t0, 1),
    }
