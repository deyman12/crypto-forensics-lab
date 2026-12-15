"""Exhaustive order-9 check in the acting group at the large
SeaSign prime (Round 159).

The prime is p = 775917001859. Round 158
(csidh_class_number_large.py) found the acting group
cl(Z[sqrt(-p)]) (discriminant -4p) has order
h = 1885365 = 3^2 * 5 * 41897 and is C3 x C628455, with
8 elements of order 3 (Sylow-3 of rank 2). Its claim "no
element of order 9" rested on a probe of 868 trial forms
and random products, NOT an exhaustive recount. This
module settles it.

METHOD. Full enumeration of all 1,885,365 reduced primitive
forms of discriminant -4p, reusing the segmented-sieve
factorisation of csidh_class_number_large
(_sieve_factor_ns), and a direct order-9 test on EVERY
form f (identity excluded):

    f2 = f * f, f3 = f2 * f            (2 compositions)
    if f3 == 1: f has order dividing 3 (counted for the
        exhaustive order-3 recount below); it cannot
        have order 9.
    else: f9 = (f3)^3                 (2 more compositions)
        f9 == 1  <=>  order(f) = 9
        (order divides 9 but not 3).

So "checked" means: for each of the 1,885,365 forms, f^3
was computed by two explicit compositions and, when f^3
is not the identity, f^9 was computed by two further
compositions and compared with the identity. Four
compositions per form at most. (General form composition
in this codebase runs ~60 us -- the ~5 us figure from
the Round 158 prime-ideal benchmark was for composition
against a fixed small-a form -- so the full scan takes
~7 min; the demo reuses its completed checkpoint with
live spot verification, see csidh_order_nine_demo.)

CROSS-CHECK (independent of the order-9 test). The same
pass recounts the elements of order 3 exhaustively
(f^3 == 1, f != identity). The Sylow-3 subgroup has order
9 (3^2 divides h, 3^3 does not), so it is either C9 or
C3 x C3. C9 has exactly 2 elements of order 3; C3 x C3
has exactly 8. A recount of 8 therefore forces the
Sylow-3 to be C3 x C3, in which every element has order
dividing 3 -- a second, purely group-theoretic proof that
no element of order 9 exists. The two lines agree only
when both the enumeration and the counts are right.

RESTART SAFETY. The scan runs in chunks of CHUNK_BP
consecutive b' values (b = 2 b') and writes a checkpoint
JSON after every chunk (forms checked so far, order-3
count and forms, any order-9 hits, reservoir sample,
next b'), so a VM restart loses at most one chunk. The
standalone driver run_order_nine.py in the Round 159
goal workspace resumes from the checkpoint.

VERDICT (measured 2026-12-15, full scan 423.6 s):
no element of order 9 exists. All 1,885,365 forms
checked, 0 hits; the same pass recounted 8 elements of
order 3, forcing Sylow-3 = C3 x C3. Round 158's
structure claim C3 x C628455 stands uncorrected.

All arithmetic is stdlib-only. Deterministic: fixed seeds.
Primality of p is NOT re-derived here: it was verified in
Round 158 by deterministic Miller-Rabin (bases 2, 3, 5, 7,
11, 13, 17, deterministic for n < 3474749660383); the
demo only re-asserts the Miller-Rabin result as a sanity
check, it does not rest the verdict on it.
"""
import json
import math
import os
import random
import tempfile
import time
from math import gcd

from platforms.signature_forensics.csidh_class_number_large import (
    P_NEW, PRIMALITY_BASES, _is_prime_mr, _sieve_factor_ns)
from platforms.signature_forensics.sidh_class_group_mumford import (
    _FormGroup, _divisors)

D_FLOOR = -4 * P_NEW
# Expected class number from Round 158 (recounted here).
H_FLOOR = 1885365
# h = 3^2 * 5 * 41897; checked in the demo.
H_FACTORS = {3: 2, 5: 1, 41897: 1}
IDENT = (1, 0, P_NEW)
# b' runs 0..B; chunks of this many b' values per checkpoint.
CHUNK_BP = 5000
# Checkpoint / result paths. The completed checkpoint
# ships with the module, so the demo loads it and also
# runs on CI, where the goal workspace does not exist.
# Without a completed checkpoint the demo falls back to
# a full live scan. The demo writes its result record
# to the system temp directory, never into the
# repository tree.
CHECKPOINT_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "csidh_order_nine_checkpoint.json")
RESULT_PATH = os.path.join(
    tempfile.gettempdir(), "order_nine_result.json")
# Reservoir sample size for the independent re-verification.
SAMPLE_SIZE = 100


def _scan_state_new():
    return {"prime": P_NEW, "bp_next": 0, "forms_checked": 0, "n3": 0,
            "order3_forms": [], "order9_forms": [],
            "sample_forms": [], "sample_eligible": 0,
            "scan_seconds": 0.0}


def _checkpoint_is_complete(path):
    """True when path holds a finished scan of this prime:
    every b' value processed and every form counted."""
    if not path or not os.path.exists(path):
        return False
    try:
        st = _read_checkpoint(path)
    except (ValueError, OSError, KeyError):
        return False
    B = math.isqrt(P_NEW // 3)
    return (st.get("prime") == P_NEW
            and st.get("forms_checked") == H_FLOOR
            and st.get("bp_next", 0) > B)


def _write_checkpoint(path, state):
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(state, fh)
    os.replace(tmp, path)


def _read_checkpoint(path):
    with open(path) as fh:
        return json.load(fh)


def _emit_form(state, grp, f, rng_sample):
    """Order-9 test + order-3 recount for one form f.
    Updates state in place."""
    a, b, c = f
    assert b * b - 4 * a * c == D_FLOOR
    state["forms_checked"] += 1
    if f == IDENT:
        return
    f2 = grp.compose(f, f)
    f3 = grp.compose(f2, f)
    if f3 == IDENT:
        # Order dividing 3 (and f != 1): order exactly 3.
        state["n3"] += 1
        state["order3_forms"].append([a, b, c])
        return
    f6 = grp.compose(f3, f3)
    f9 = grp.compose(f6, f3)
    if f9 == IDENT:
        state["order9_forms"].append([a, b, c])
    # Reservoir sample of non-identity, non-order-3 forms
    # for the independent re-verification (fixed-seed
    # Random). sample_eligible counts the forms that reach
    # this code, so the reservoir is uniform over them.
    state["sample_eligible"] = state.get("sample_eligible", 0) + 1
    n = state["sample_eligible"]
    if len(state["sample_forms"]) < SAMPLE_SIZE:
        state["sample_forms"].append([a, b, c])
    else:
        j = rng_sample.randrange(n)
        if j < SAMPLE_SIZE:
            state["sample_forms"][j] = [a, b, c]


def exhaustive_order9_scan(checkpoint_path=None, chunk_bp=CHUNK_BP,
                           resume=True):
    """Exhaustively test every reduced form of discriminant
    -4p for order 9, in b' chunks with JSON checkpoints.
    Returns the scan state dict. When resume is true and a
    checkpoint exists, continues from its bp_next (the
    sieve is recomputed deterministically, then b' values
    below bp_next are skipped without testing)."""
    grp = _FormGroup(D_FLOOR, IDENT)
    state = _scan_state_new()
    if checkpoint_path and resume and os.path.exists(checkpoint_path):
        state = _read_checkpoint(checkpoint_path)
    # Deterministic sampling stream. On a fresh run the
    # seed is 15909; on a resume it is shifted by the
    # number of forms already checked, so the resumed
    # stream does not repeat the earlier draws. The
    # stored sample itself is kept as-is on resume.
    rng_sample = random.Random(15909 + state["forms_checked"])
    t0 = time.time()
    B = math.isqrt(P_NEW // 3)
    facs = _sieve_factor_ns(P_NEW, B, lambda b: b * b + P_NEW,
                            False, True)
    bp_start = state["bp_next"]
    chunk_lo = bp_start
    while chunk_lo <= B:
        chunk_hi = min(B, chunk_lo + chunk_bp - 1)
        for bp in range(chunk_lo, chunk_hi + 1):
            N = bp * bp + P_NEW
            b = 2 * bp
            for a in _divisors(dict(facs[bp])):
                if a < b:
                    continue
                if a * a > N:
                    break
                c = N // a
                if gcd(gcd(a, b), c) != 1:
                    continue
                if bp == 0:
                    _emit_form(state, grp, (a, 0, c), rng_sample)
                else:
                    _emit_form(state, grp, (a, b, c), rng_sample)
                    if b != a and a != c:
                        _emit_form(state, grp, (a, -b, c),
                                   rng_sample)
        state["bp_next"] = chunk_hi + 1
        state["scan_seconds"] = round(
            state.get("scan_seconds", 0.0) + (time.time() - t0), 3)
        t0 = time.time()
        if checkpoint_path:
            os.makedirs(os.path.dirname(checkpoint_path),
                        exist_ok=True)
            _write_checkpoint(checkpoint_path, state)
        chunk_lo = chunk_hi + 1
    state["scan_seconds"] = round(state.get("scan_seconds", 0.0), 3)
    return state


def _verify_sample(grp, sample_forms):
    """Independent re-verification of sampled forms.
    Two code paths per form: grp.power (binary
    exponentiation) and the 4-composition chain used by
    the scan (f^3 = f*f*f, then f^9 = (f^3)^3). The
    sample holds non-identity, non-order-3 forms, so a
    correct scan implies power(f, 3) != 1 and
    power(f, 9) != 1 for every one of them, and the two
    paths must agree. Returns (n_verified, n_order9)."""
    n9 = 0
    for a, b, c in sample_forms:
        f = (a, b, c)
        p3 = grp.power(f, 3)
        p9 = grp.power(f, 9)
        assert p3 != grp.ident and p9 != grp.ident, f
        f2 = grp.compose(f, f)
        f3 = grp.compose(f2, f)
        assert f3 == p3, f
        assert f3 != grp.ident
        f6 = grp.compose(f3, f3)
        f9 = grp.compose(f6, f3)
        assert f9 == p9, f
        if p9 == grp.ident:
            n9 += 1
    return len(sample_forms), n9


def csidh_order_nine_demo() -> dict:
    t_start = time.time()
    # ---- 1. sanity: p prime, h factorisation ----
    assert _is_prime_mr(P_NEW, PRIMALITY_BASES)
    prod = 1
    for q, e in H_FACTORS.items():
        prod *= q ** e
    assert prod == H_FLOOR
    assert P_NEW % 8 == 3  # as in Round 158

    # ---- 2. exhaustive scan (checkpointed) ----
    # The full 4-composition scan of all 1,885,365 forms
    # takes ~8 min (general form composition in this
    # codebase runs ~60 us, not the ~5 us of the
    # prime-ideal benchmark in Round 158), which is over
    # the demo budget. So the demo reuses a completed
    # checkpoint when one exists and re-verifies it live
    # (step 3); it runs the full live scan only when no
    # completed checkpoint is present. The standalone
    # driver (run_order_nine.py) always runs/resumes the
    # full scan.
    if _checkpoint_is_complete(CHECKPOINT_PATH):
        state = _read_checkpoint(CHECKPOINT_PATH)
        scan_mode = ("loaded completed checkpoint "
                     "(%d forms; cumulative scan %.1f s "
                     "across sessions)"
                     % (state["forms_checked"],
                        state["scan_seconds"]))
    else:
        state = exhaustive_order9_scan(CHECKPOINT_PATH, resume=False)
        scan_mode = ("full live scan (%.1f s)"
                     % state["scan_seconds"])
    forms_checked = state["forms_checked"]
    n3 = state["n3"]
    hits = [tuple(f) for f in state["order9_forms"]]
    assert forms_checked == H_FLOOR, (forms_checked, H_FLOOR)

    # ---- 3. independent spot verification ----
    grp = _FormGroup(D_FLOOR, IDENT)
    n_sample, n9_sample = _verify_sample(grp, state["sample_forms"])
    # Re-verify every order-3 form found, via grp.power.
    for a, b, c in state["order3_forms"]:
        f = (a, b, c)
        assert f != IDENT
        assert grp.power(f, 3) == IDENT
        assert grp.power(f, 9) == IDENT
    # Re-verify every order-9 hit, if any, via grp.power
    # and the divisor-search order.
    for f in hits:
        assert grp.power(f, 9) == IDENT
        assert grp.power(f, 3) != IDENT
        assert grp.order(f, H_FLOOR) == 9

    # ---- 4. verdict ----
    # Sylow-3 has order 9. n3 = 8 forces it to be C3 x C3
    # (C9 would have exactly 2 elements of order 3), in
    # which every element has order dividing 3.
    sylow3 = ("C3 x C3" if n3 == 8 else
              "C9" if n3 == 2 else "undetermined (n3=%d)" % n3)
    order9_exists = len(hits) > 0
    method = (
        "exhaustive enumeration of all %d reduced primitive "
        "forms of discriminant -4p (segmented-sieve factored "
        "enumeration, checkpointed every %d b' values at %s; "
        "%s): every form tested for order 9 by "
        "f^3 = f*f*f and, when f^3 != 1, f^9 = (f^3)^3, "
        "comparing with the identity (at most 4 compositions "
        "per form; general composition in this codebase runs "
        "~60 us, so the full scan takes ~8 min and the demo "
        "reuses its completed checkpoint with live spot "
        "verification). %d element(s) of order 9 found. Same "
        "pass recounted elements of order 3 exhaustively: %d "
        "(Sylow-3 of order 9 is %s; C9 would have exactly 2 "
        "elements of order 3, C3 x C3 exactly 8). Spot "
        "verification: %d sampled forms re-tested live via "
        "both grp.power (binary exponentiation) and the "
        "4-composition chain, %d of order 9 among them; all "
        "%d order-3 forms re-verified via grp.power(f, 3) == 1."
        % (forms_checked, CHUNK_BP, CHECKPOINT_PATH, scan_mode,
           len(hits), n3, sylow3,
           n_sample, n9_sample, n3))
    result = {
        "prime": P_NEW,
        "prime_is_prime": True,
        "primality_bases": list(PRIMALITY_BASES),
        "class_number_floor_order": H_FLOOR,
        "forms_checked": forms_checked,
        "forms_checked_exhaustive": forms_checked == H_FLOOR,
        "order_9_element_exists": order9_exists,
        "order_9_elements": [list(f) for f in hits],
        "order_3_elements_count": n3,
        "order_3_elements": state["order3_forms"],
        "sylow_3_structure": sylow3,
        "class_group_structure": (
            "C3 x C%d (Sylow-3 %s; no element of order 9)"
            % (H_FLOOR // 3, sylow3)) if not order9_exists else (
            "CORRECTED: Sylow-3 has exponent 9; Round 158 "
            "structure C3 x C%d is wrong" % (H_FLOOR // 3)),
        "spot_verification": {
            "sample_forms_retested": n_sample,
            "order_9_in_sample": n9_sample,
            "order_3_forms_reverified": n3},
        "checkpoint_path": CHECKPOINT_PATH,
        "scan_mode": scan_mode,
        "scan_seconds": state["scan_seconds"],
        "method": method,
        "total_seconds": time.time() - t_start}
    os.makedirs(os.path.dirname(RESULT_PATH), exist_ok=True)
    with open(RESULT_PATH, "w") as fh:
        json.dump(result, fh, indent=2)
    return result
