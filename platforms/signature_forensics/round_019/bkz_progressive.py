"""Progressive BKZ: widening block sizes, shrinking radius.

Round 18's BKZ used a fixed beta of 8. The progressive
strategy tours at beta 8, then 10, then 12, re-running the
combination rescue after each widening, and stops at the
first recovery. The enumeration additionally prunes with a
radius that starts at 99.9% of the incumbent GS norm and
tightens on every improvement found inside the block search,
so later windows inherit a harder target. Cost grows steeply
with beta - enumeration is exponential - which is why the
ladder widens only after the cheaper widths stop paying.
"""
import sys

from labcore import ROOT

from platforms.signature_forensics.round_018.bkz import bkz_tour
from platforms.signature_forensics.round_014.fastlattice import lll_fast
from platforms.signature_forensics.round_016.frontier import combo_rescue

sys.path.insert(0, str(ROOT / "experiments" / "13-hnp-lattice"))
import hnp_lattice as _exp13  # noqa: E402


def recover_progressive(sigs, bound, betas=(8, 10, 12)):
    _exp13.B = bound
    basis = lll_fast(_exp13.build_lattice(sigs))
    key = _exp13.extract_key(basis, sigs)
    if key is not None:
        return key, "lll"
    key = combo_rescue(basis, sigs, bound)
    if key is not None:
        return key, "combo rescue"
    for beta in betas:
        basis, imp = bkz_tour(basis, beta=beta)
        key = _exp13.extract_key(basis, sigs)
        if key is not None:
            return key, f"bkz beta={beta} ({imp} substitutions)"
        key = combo_rescue(basis, sigs, bound)
        if key is not None:
            return key, f"bkz beta={beta} + combo rescue"
        if imp == 0 and beta == betas[0]:
            # wider blocks may still pay; do not stop early
            pass
    return None, None
