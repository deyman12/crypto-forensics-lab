"""CKKS triple bootstrap: three bootstraps in sequence (Round 155).

Round 154 solved the double bootstrap. The mechanism: a
bootstrap only accepts an input at the exhausted modulus
q_small = DELTA = 2^20. ModRaise then lifts coefficients
of at most about 3 * DELTA, so the CoeffToSlot slots are
the true coefficients plus small integer wraps K in
[0, 3] - inside the sine EvalMod's fit range [-8, 8].
Bootstrapping a ciphertext at a larger modulus instead
lifts coefficients up to 3 * q_in, the slots reach order
q_in / DELTA, the degree-71 Chebyshev sine (fit only on
[-8, 8]) returns garbage amplified by ~6.6e11, and the
decrypted error is of order 1e84. The fix is a
precondition, not a code change in the bootstrap: exhaust
the modulus to DELTA before every bootstrap after the
first, by multiplying by an encryption of 1 once per
level (14 multiplies from 2^300 to 2^20, about 7e-6 added
error per exhaustion, measured in Round 154).

This module applies that fix twice in a row - a third
bootstrap after a second - and then runs a deeper
post-bootstrap circuit than Rounds 153/154: x^64 by
repeated squaring (x^4 -> x^8 -> x^16 -> x^32 -> x^64),
plus, as a usable-circuit comparison, the Round 153
Horner geometric series p(t) = sum_{k=0}^{13} t^k in
t = x^4 (13 multiplies, values staying near 1). The
x^64 circuit is chosen because it is the natural
continuation of the Round 153/154 continuity checks
(x^8, x^16) and because it stresses the noise floor:
the inputs are all below 1 in magnitude, so every
squaring shrinks the signal while the absolute noise
stays roughly constant, and the smallest slot
(0.1^64 = 1e-64) falls far below the noise floor. The
Horner circuit is kept alongside it so that a deep
circuit whose values stay near 1 can still be judged
usable after the third refresh.

Noise accumulation across three bootstraps, measured
below. Each bootstrap adds three things: the EvalMod
fit error (degree-71 Chebyshev sine on [-8, 8], fit
error ~3.7e-05, plus the arcsin stage), the rescale
noise of the ~81 EvalMod levels plus CoeffToSlot /
SlotToCoeff, and the noise already present in the
input ciphertext, which the bootstrap preserves
rather than removing. Each exhaustion between
bootstraps adds only about 1e-6 of error or less in
this run (2.6e-9 before the second bootstrap, 1.3e-6
before the third; Round 154 measured about 7e-6). So the x^4 error grows
from bootstrap to bootstrap roughly additively - a
few 1e-2 per refresh in this toy - and the deep
circuit after the third bootstrap inherits that
accumulated error multiplied by the circuit's own
amplification: squaring doubles the relative error
per step on values near 1, and on values far below 1
the absolute error simply persists while the signal
vanishes, which is why x^64 is reported honestly
rather than tuned to pass.
"""
import time

from platforms.signature_forensics.ckks_bootstrapping import (
    DELTA, NSLOT, Q_START)
from platforms.signature_forensics.round_154.ckks_double_bootstrap_rootcause import (
    _exhaust_by_one, _instrumented_bootstrap)
from platforms.signature_forensics.ckks_wide_evalmod import (
    CKKSWideEvalMod, Q_BIG_WIDE, RANGE_WIDE, _mod_drop)

HORNER_TERMS = 13
SEED = 151


def _deep_x64(ck, ct, q, x):
    """Repeated squaring x^4 -> x^8 -> x^16 -> x^32 ->
    x^64, measuring the max absolute error at each
    power. Returns (errors_by_power, modulus_bits)."""
    want = {p: [complex(v ** p, 0) for v in x]
            for p in (8, 16, 32, 64)}
    errors = {}
    cur, cq = ct, q
    for p in (8, 16, 32, 64):
        cur, cq = ck.multiply(cur, cur, cq)
        got = ck.decrypt(cur, cq)
        errors[p] = max(abs(g - w)
                        for g, w in zip(got, want[p]))
    return errors, cq.bit_length()


def _horner_series(ck, tct, tq, x):
    """p(t) = sum_{k=0}^{13} t^k in t = x^4 by Horner
    (13 multiplies), t modulus-dropped to the running
    result's modulus at each step, as in Round 153.
    Returns (max_error, modulus_bits)."""
    one_ct = ck.encrypt([1.0 + 0j] * NSLOT, q=tq)
    res = one_ct
    rq = tq
    for _ in range(HORNER_TERMS):
        t_drop = _mod_drop(tct, rq)
        res, rq = ck.multiply(res, t_drop, rq)
        res = ck.add_plain(res, [1.0] * NSLOT, rq)
    got = ck.decrypt(res, rq)
    want = [complex(sum((v ** 4) ** k
                        for k in range(HORNER_TERMS + 1)), 0)
            for v in x]
    return (max(abs(g - w) for g, w in zip(got, want)),
            rq.bit_length())


def ckks_triple_bootstrap_demo() -> dict:
    t0 = time.time()
    ck = CKKSWideEvalMod(seed=SEED, qmax=Q_BIG_WIDE)
    x = [0.5, -0.25, 0.4, 0.1]
    xc = [complex(v, 0) for v in x]
    x4 = [v ** 4 for v in x]
    x8 = [v ** 8 for v in x]
    want4 = [complex(v, 0) for v in x4]
    want8 = [complex(v, 0) for v in x8]

    # Fresh exhausted x^4.
    ct = ck.encrypt(xc, q=Q_START)
    sq, q = ck.multiply(ct, ct, Q_START)
    sq2, q2 = ck.multiply(sq, sq, q)
    assert q2 == DELTA, "modulus should be exhausted"

    # Control: a fresh ciphertext bootstrapped once,
    # as in Round 154, with its own deep circuits.
    # Control: a fresh ciphertext bootstrapped once,
    # as in Round 154, with its own deep circuits. The
    # instrumented run already returns the output
    # ciphertext, so no second bootstrap is needed.
    ctrl, ctrl_ct, ctrl_q = _instrumented_bootstrap(
        ck, sq2, q2, x4, "control: fresh x^4 at DELTA")
    ctrl_wmin, ctrl_wmax = ctrl["stage2c_coefftoslot_wrap_range"]
    ctrl_err4 = ctrl["stage4_output_max_error"]
    ctrl_x64, ctrl_x64_qbits = _deep_x64(ck, ctrl_ct, ctrl_q, x)
    ctrl_horner, ctrl_horner_qbits = _horner_series(
        ck, ctrl_ct, ctrl_q, x)

    # Bootstrap 1 (plain wide bootstrap on the fresh
    # exhausted x^4; no exhaustion needed before it).
    t1 = time.time()
    out1, q3, w1min, w1max = ck.bootstrap_wide(sq2, q2)
    first_seconds = round(time.time() - t1, 1)
    err4_first = max(abs(g - w)
                     for g, w in zip(ck.decrypt(out1, q3), want4))
    sq3, q4 = ck.multiply(out1, out1, q3)
    err8_first = max(abs(g - w)
                     for g, w in zip(ck.decrypt(sq3, q4), want8))

    # Bootstrap 2: exhaust out1 (x^4) to DELTA, then
    # bootstrap with per-stage instrumentation.
    t1 = time.time()
    ex1_ct, ex1_q, n_mul1 = _exhaust_by_one(ck, out1, q3)
    exhaust1_seconds = round(time.time() - t1, 1)
    err4_exhaust1 = max(
        abs(g - w)
        for g, w in zip(ck.decrypt(ex1_ct, ex1_q), want4))
    exhaust1_added_error = err4_exhaust1 - err4_first
    fix2, out2, q6 = _instrumented_bootstrap(
        ck, ex1_ct, ex1_q, x4,
        "second bootstrap after exhaustion to DELTA")
    err4_second = fix2["stage4_output_max_error"]
    w2min, w2max = fix2["stage2c_coefftoslot_wrap_range"]
    sq4, q7 = ck.multiply(out2, out2, q6)
    err8_second = max(abs(g - w)
                      for g, w in zip(ck.decrypt(sq4, q7), want8))

    # Bootstrap 3: exhaust out2 (x^4) to DELTA again,
    # then bootstrap with per-stage instrumentation.
    t1 = time.time()
    ex2_ct, ex2_q, n_mul2 = _exhaust_by_one(ck, out2, q6)
    exhaust2_seconds = round(time.time() - t1, 1)
    err4_exhaust2 = max(
        abs(g - w)
        for g, w in zip(ck.decrypt(ex2_ct, ex2_q), want4))
    exhaust2_added_error = err4_exhaust2 - err4_second
    fix3, out3, q9 = _instrumented_bootstrap(
        ck, ex2_ct, ex2_q, x4,
        "third bootstrap after exhaustion to DELTA")
    err4_third = fix3["stage4_output_max_error"]
    w3min, w3max = fix3["stage2c_coefftoslot_wrap_range"]
    sq5, q10 = ck.multiply(out3, out3, q9)
    err8_third = max(abs(g - w)
                     for g, w in zip(ck.decrypt(sq5, q10), want8))

    # Deep circuits after the third bootstrap.
    x64_errs, x64_qbits = _deep_x64(ck, out3, q9, x)
    horner_err, horner_qbits = _horner_series(ck, out3, q9, x)

    return {
        "slots": NSLOT,
        "scale_bits": 20,
        "seed": SEED,
        "bootstrap_modulus_bits": Q_BIG_WIDE.bit_length(),
        "evalmod_range": RANGE_WIDE,
        "input": x,
        "control": ctrl,
        "control_bootstrap_wrap_range": [ctrl_wmin, ctrl_wmax],
        "control_modulus_after_bootstrap_bits":
            ctrl_q.bit_length(),
        "control_x4_after_bootstrap_max_error": ctrl_err4,
        "control_x64_errors_by_power": ctrl_x64,
        "control_x64_after_bootstrap_max_error": ctrl_x64[64],
        "control_x64_modulus_bits": ctrl_x64_qbits,
        "control_horner_max_error": ctrl_horner,
        "control_horner_modulus_bits": ctrl_horner_qbits,
        # Bootstrap 1.
        "first_bootstrap_seconds": first_seconds,
        "first_bootstrap_wrap_range": [w1min, w1max],
        "modulus_after_first_bootstrap_bits": q3.bit_length(),
        "x4_after_first_bootstrap_max_error": err4_first,
        "x8_after_first_bootstrap_max_error": err8_first,
        "exhaustion_before_first_bootstrap_multiplies": 0,
        "exhaustion_before_first_bootstrap_seconds": 0.0,
        "exhaustion_before_first_bootstrap_added_error": 0.0,
        # Bootstrap 2.
        "exhaustion_before_second_bootstrap_multiplies": n_mul1,
        "exhaustion_before_second_bootstrap_seconds":
            exhaust1_seconds,
        "exhaustion_before_second_bootstrap_added_error":
            exhaust1_added_error,
        "x4_after_exhaustion_before_second_bootstrap":
            err4_exhaust1,
        "second_bootstrap": fix2,
        "second_bootstrap_wrap_range": [w2min, w2max],
        "modulus_after_second_bootstrap_bits": q6.bit_length(),
        "x4_after_second_bootstrap_max_error": err4_second,
        "x8_after_second_bootstrap_max_error": err8_second,
        # Bootstrap 3.
        "exhaustion_before_third_bootstrap_multiplies": n_mul2,
        "exhaustion_before_third_bootstrap_seconds":
            exhaust2_seconds,
        "exhaustion_before_third_bootstrap_added_error":
            exhaust2_added_error,
        "x4_after_exhaustion_before_third_bootstrap":
            err4_exhaust2,
        "third_bootstrap": fix3,
        "third_bootstrap_wrap_range": [w3min, w3max],
        "modulus_after_third_bootstrap_bits": q9.bit_length(),
        "x4_after_third_bootstrap_max_error": err4_third,
        "x8_after_third_bootstrap_max_error": err8_third,
        # Deep circuits after the third bootstrap.
        "deep_circuit": (
            "x^64 by repeated squaring x^4 -> x^8 -> x^16 -> "
            "x^32 -> x^64 (4 multiplies), plus the Round 153 "
            "Horner geometric series p(t) = sum_{k=0}^{13} t^k "
            "in t = x^4 (13 multiplies) as a usable-circuit "
            "comparison whose values stay near 1"),
        "x64_after_third_bootstrap_errors_by_power": x64_errs,
        "x64_after_third_bootstrap_max_error": x64_errs[64],
        "x8_after_third_bootstrap_via_deep_circuit_max_error":
            x64_errs[8],
        "x16_after_third_bootstrap_max_error": x64_errs[16],
        "x32_after_third_bootstrap_max_error": x64_errs[32],
        "x64_modulus_bits": x64_qbits,
        "horner_after_third_bootstrap_max_error": horner_err,
        "horner_after_third_bootstrap_modulus_bits":
            horner_qbits,
        "horner_terms": HORNER_TERMS,
        "triple_bootstrap_works": (
            err4_third < 0.1 and err8_third < 0.01
            and w3min >= -RANGE_WIDE and w3max <= RANGE_WIDE),
        "total_seconds": round(time.time() - t0, 1),
    }
