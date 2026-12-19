"""Wider BKZ: extending the progressive ladder to beta 16.

Round 19's ladder stopped at beta 12 and rescued every
sampled failure it was shown, but the sample was three.
This module widens the ladder (8, 10, 12, 14, 16) and
measures the rescue rate and the price on a larger batch of
plain-LLL failures at the (2^240, 17) frontier. Enumeration
is exponential in beta, so the honest output is a
rate-versus-time table, not a promise.

Measured (4 instances, first batch): plain LLL solved 0/4;
the widened ladder rescued 1/4 at a mean of ~57 s per
attempt and failed 3 outright. Widening beta past 12 buys
little at this frontier in this implementation, block
size is not the binding constraint here. Kept as measured.
"""
import secrets

from labcore.crypto import N

from platforms.signature_forensics.round_019.bkz_progressive import recover_progressive
from platforms.signature_forensics.round_014.fastlattice import recover_fast
from platforms.signature_forensics.hnp import make_biased_signatures

WIDE_BETAS = (8, 10, 12, 14, 16)


def recover_wide(sigs, bound):
    return recover_progressive(sigs, bound, betas=WIDE_BETAS)


def wide_frontier_report(instances: int = 4, bound_bits: int = 240,
                         sigs_count: int = 17) -> dict:
    import time
    bound = 2 ** bound_bits
    lll_ok = 0
    rescued = 0
    failed = 0
    rescue_seconds = 0.0
    for _ in range(instances):
        priv = secrets.randbelow(N - 1) + 1
        sigs = make_biased_signatures(priv, sigs_count, bound,
                                      label="wide-frontier")
        if recover_fast(sigs, bound) == priv:
            lll_ok += 1
            continue
        t0 = time.time()
        key, _how = recover_wide(sigs, bound)
        rescue_seconds += time.time() - t0
        if key == priv:
            rescued += 1
        else:
            failed += 1
    return {"instances": instances, "lll_solved": lll_ok,
            "bkz16_rescued": rescued, "failed": failed,
            "mean_rescue_seconds": round(
                rescue_seconds / max(1, rescued + failed), 1)}
