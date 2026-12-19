"""CKKS double bootstrap: root cause of the Round 153 failure, and the fix.

Round 153 shipped the wide EvalMod (sine/Chebyshev degree 71 on
[-8, 8], bootstrap modulus 2^2000) and documented an open problem:
bootstrapping x^8 or x^16 after the first refresh returned
CoeffToSlot wraps of order 2^250 and a decrypted error of order
1e84, on both the Round 152 class and the wide subclass, while a
fresh ciphertext bootstrapped fine. The failure was suspected
inside the CoeffToSlot _re_im/linmap rescale pipeline at a large
input modulus. That suspicion was wrong. This module instruments
the bootstrap stage by stage (ModRaise, CoeffToSlot, EvalMod,
SlotToCoeff, with _re_im and each linmap measured separately) on
a fresh exhausted ciphertext, on a post-bootstrap ciphertext
bootstrapped directly, and on a post-bootstrap ciphertext
exhausted first, and it pins the mechanism down with numbers.

The mechanism, measured. A bootstrap only accepts an input at
the exhausted modulus q_small = DELTA = 2^20. ModRaise then
lifts the polynomial P = m + e + q_small * K, whose coefficients
are at most about 3 * q_small (measured 3.0 * q_small in both
the control and the failing run), so the CoeffToSlot slots
P / DELTA are the true coefficients plus small integer wraps K
in [0, 3] - inside the sine EvalMod's fit range [-8, 8]. The
Round 153 attempt instead bootstrapped x^8 directly at its
modulus q_in = 2^281, without exhausting it. ModRaise is exact
there too, but the lifted coefficients are up to 3 * q_in
(measured max 5.8e84), so the CoeffToSlot slots are of order
q_in / DELTA = 2^261 (measured wrap range [-1.9e78, 5.6e78]).
The sine EvalMod is a degree-71 Chebyshev polynomial
fit only on [-8, 8]; evaluated at |t| ~ 1e78 it grows like
(t / 8)^71 and returns garbage (measured EvalMod output max
slot 3.7e90, an amplification of 6.6e11 over its input),
and SlotToCoeff maps that garbage back to a decrypted
error of order 1e84 (measured 1.9e84). The _re_im/linmap
rescale pipeline is exonerated: in the failing run its outputs
track their plaintext predictions to a relative error of about
1e-6 (float diagnostic precision on 1e79-magnitude values) -
it faithfully transports the huge values, it does not create
them. The first stage whose output leaves every valid range
is CoeffToSlot, and the destructive step is EvalMod.

The fix, measured. Exhaust the modulus to DELTA before the
second bootstrap: multiply the post-bootstrap ciphertext by
an encryption of 1 once per level (14 multiplies from 2^300
to 2^20; the message is unchanged, the added error is about
7e-6). The second bootstrap then has wraps in [0, 3] and
decrypts x^4 with max error 0.038, and squaring to x^8 after
it gives max error 0.0021 - a real, working double bootstrap.
A plain modulus drop to DELTA is an exact cross-check (it adds
no error at all here) and its second bootstrap gives x^4 with
max error 0.051. The lesson is a precondition, not a code
change in the bootstrap itself: bootstrapping only refreshes
a modulus-exhausted ciphertext, and the EvalMod's fit range
is the tripwire that catches a caller who skips that step.
"""
import time

from platforms.signature_forensics.ckks_bootstrapping import (
    DELTA, NSLOT, Q_START, _center, _padd, _pmul,
    L1_IM, L1_RE, L2_IM, L2_RE)
from platforms.signature_forensics.ckks_wide_evalmod import (
    CKKSWideEvalMod, Q_BIG_WIDE, RANGE_WIDE, _mod_drop)


def _linmap_plain(L, slots):
    """Plaintext prediction of a linmap's slot output."""
    return [sum(L[i][j] * slots[j] for j in range(NSLOT))
            for i in range(NSLOT)]


def _instrumented_bootstrap(ck, ct, q_in, expected_vec, label):
    """Run the wide bootstrap with a decrypt-and-measure after
    each stage. ``expected_vec`` is the message the input
    ciphertext should hold. Returns (report, out_ct, q_out).
    The decryption of intermediate ciphertexts is a diagnostic
    only; the bootstrap computation itself is fully
    homomorphic and never uses the decrypted values."""
    r = {"label": label, "input_modulus_bits": q_in.bit_length()}
    want = [complex(v, 0) for v in expected_vec]
    t0 = time.time()
    # Stage 0: the input ciphertext itself.
    dec0 = ck.decrypt(ct, q_in)
    r["stage0_input_max_error"] = max(
        abs(g - w) for g, w in zip(dec0, want))
    r["stage0_input_max_abs_slot"] = max(abs(v) for v in dec0)
    # Stage 1: ModRaise (exact lift of the components).
    ct_big = ([v % Q_BIG_WIDE for v in ct[0]],
              [v % Q_BIG_WIDE for v in ct[1]])
    P = _padd(ct_big[1], _pmul(ct_big[0], ck.s, Q_BIG_WIDE),
              Q_BIG_WIDE)
    Pc = [_center(v, Q_BIG_WIDE) for v in P]
    r["stage1_modraise_max_abs_coeff"] = float(
        max(abs(v) for v in Pc))
    r["stage1_modraise_max_abs_coeff_over_q_in"] = (
        max(abs(v) for v in Pc) / q_in)
    dec_big = ck.decrypt(ct_big, Q_BIG_WIDE)
    r["stage1_modraise_max_abs_slot"] = max(
        abs(v) for v in dec_big)
    # Stage 2a: _re_im (conjugation + halving).
    re_ct, im_ct, q2 = ck._re_im(ct_big, Q_BIG_WIDE)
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
        r["stage2c_coefftoslot_max_abs_slot"] / RANGE_WIDE)
    exp_low = [complex(Pc[k] / DELTA, 0) for k in range(NSLOT)]
    exp_high = [complex(Pc[NSLOT + k] / DELTA, 0)
                for k in range(NSLOT)]
    err_c2s = max(
        max(abs(g - w) for g, w in zip(low_vals, exp_low)),
        max(abs(g - w) for g, w in zip(high_vals, exp_high)))
    r["stage2c_coefftoslot_max_rel_error_vs_coeffs"] = (
        err_c2s / r["stage2c_coefftoslot_max_abs_slot"])
    # Stage 3: EvalMod (sine + arcsin).
    e_low, q4 = ck._eval_sine_wide(c_low, q3)
    e_high, _ = ck._eval_sine_wide(c_high, q3)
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


def _exhaust_by_one(ck, ct, q):
    """Consume levels honestly: multiply by an encryption of 1
    until the modulus is DELTA. The message is unchanged, one
    level per multiply. Returns (ct, q, n_multiplies)."""
    n = 0
    while q != DELTA:
        one = ck.encrypt([1.0 + 0j] * NSLOT, q=q)
        ct, q = ck.multiply(ct, one, q)
        n += 1
        if n > 40:
            raise RuntimeError("exhaustion did not converge")
    return ct, q, n


def ckks_double_bootstrap_rootcause_demo() -> dict:
    t0 = time.time()
    ck = CKKSWideEvalMod(seed=151, qmax=Q_BIG_WIDE)
    x = [0.5, -0.25, 0.4, 0.1]
    xc = [complex(v, 0) for v in x]
    x4 = [v ** 4 for v in x]
    x8 = [v ** 8 for v in x]
    want4 = [complex(v, 0) for v in x4]
    want8 = [complex(v, 0) for v in x8]

    # Fresh exhausted x^4, the control.
    ct = ck.encrypt(xc, q=Q_START)
    sq, q = ck.multiply(ct, ct, Q_START)
    sq2, q2 = ck.multiply(sq, sq, q)
    assert q2 == DELTA, "modulus should be exhausted"
    ctrl, _, _ = _instrumented_bootstrap(
        ck, sq2, q2, x4, "control: fresh x^4 at DELTA")

    # First (wide) bootstrap, plain, then x^8 after it.
    t1 = time.time()
    out1, q3, wmin, wmax = ck.bootstrap_wide(sq2, q2)
    first_seconds = round(time.time() - t1, 1)
    err4_first = max(abs(g - w)
                     for g, w in zip(ck.decrypt(out1, q3), want4))
    sq3, q4 = ck.multiply(out1, out1, q3)
    err8_first = max(abs(g - w)
                     for g, w in zip(ck.decrypt(sq3, q4), want8))

    # Failure reproduction: bootstrap x^8 directly at q4,
    # without exhausting it first (the Round 153 attempt).
    fail, _, _ = _instrumented_bootstrap(
        ck, sq3, q4, x8,
        "failure: direct bootstrap of x^8 at q4, not exhausted")

    # Fix: exhaust the post-bootstrap x^4 to DELTA by
    # multiplying by 1, then bootstrap a second time.
    t1 = time.time()
    ex_ct, ex_q, n_mul = _exhaust_by_one(ck, out1, q3)
    exhaust_seconds = round(time.time() - t1, 1)
    err4_exhausted = max(
        abs(g - w)
        for g, w in zip(ck.decrypt(ex_ct, ex_q), want4))
    fix, out2, q6 = _instrumented_bootstrap(
        ck, ex_ct, ex_q, x4,
        "fix: second bootstrap after exhaustion to DELTA")
    err4_second = fix["stage4_output_max_error"]
    sq4, q7 = ck.multiply(out2, out2, q6)
    err8_second = max(abs(g - w)
                      for g, w in zip(ck.decrypt(sq4, q7), want8))

    # Cross-check: a plain modulus drop exhausts exactly,
    # and its second bootstrap works too.
    drop_ct = _mod_drop(out1, DELTA)
    err4_drop = max(
        abs(g - w)
        for g, w in zip(ck.decrypt(drop_ct, DELTA), want4))
    out3, q8, w3min, w3max = ck.bootstrap_wide(drop_ct, DELTA)
    err4_drop_second = max(
        abs(g - w)
        for g, w in zip(ck.decrypt(out3, q8), want4))

    return {
        "slots": NSLOT,
        "scale_bits": 20,
        "bootstrap_modulus_bits": Q_BIG_WIDE.bit_length(),
        "evalmod_range": RANGE_WIDE,
        "input": x,
        "control": ctrl,
        "first_bootstrap_seconds": first_seconds,
        "first_bootstrap_wrap_range": [wmin, wmax],
        "modulus_after_first_bootstrap_bits": q3.bit_length(),
        "x4_after_first_bootstrap_max_error": err4_first,
        "x8_after_first_bootstrap_max_error": err8_first,
        "x8_modulus_bits_before_second_attempt": q4.bit_length(),
        "failure": fail,
        "exhaustion_multiplies_by_one": n_mul,
        "exhaustion_seconds": exhaust_seconds,
        "x4_after_exhaustion_max_error": err4_exhausted,
        "fix": fix,
        "post_second_bootstrap_x4_max_error": err4_second,
        "x8_after_second_bootstrap_max_error": err8_second,
        "modulus_after_second_bootstrap_bits": q6.bit_length(),
        "x4_after_mod_drop_max_error": err4_drop,
        "mod_drop_second_bootstrap_wrap_range": [w3min, w3max],
        "mod_drop_post_second_bootstrap_x4_max_error":
            err4_drop_second,
        "double_bootstrap_works": (
            err4_second < 0.1 and err8_second < 0.01),
        "root_cause": (
            "second bootstrap called on a ciphertext at modulus "
            "2^281 instead of the exhausted DELTA: ModRaise lifts "
            "coefficients up to 3*q_in, CoeffToSlot slots reach "
            "order q_in/DELTA = 2^261, far outside the sine "
            "EvalMod fit range [-8, 8], so the degree-71 "
            "Chebyshev sine returns garbage of order 1e90"),
        "fix_description": (
            "exhaust the modulus to DELTA before bootstrapping "
            "again (14 multiplies by encrypt(1), or an exact "
            "modulus drop); the _re_im/linmap rescale pipeline "
            "is exonerated - it faithfully transports the huge "
            "values and does not create them"),
        "total_seconds": round(time.time() - t0, 1),
    }
