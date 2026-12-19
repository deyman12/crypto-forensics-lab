"""Three missing words: an honest framework, not a fake run.

Three missing words means 2048^3 = 8.6 billion combinations.
Two structural facts decide everything:

1. There is no partial pruning. The BIP39 checksum is a
   SHA-256 nibble of the full entropy; the avalanche effect
   means no position can be filtered before all three words
   are chosen. Anyone claiming incremental pruning is selling
   something.
2. The work factorizes by the first missing word: 2,048
   independent two-word slices. This module measures slices
   with the fast Stage A filter and extrapolates honestly:
   Stage A alone is hours of single-core compute, and Stage B
   (hundreds of millions of checksum survivors) is out of
   reach for this workbench by orders of magnitude.

The deliverable is the measurement and the verdict, which is
what a recovery professional owes a client before billing.
"""
import hashlib

from labcore.bench import timed
from labcore.bip import WORDS, mnemonic_from_entropy

from platforms.recovery_workbench.seed_recovery.stagea import stage_a_fast

POSITIONS = (2, 7, 10)


def measure_slices(slices: int = 2) -> dict:
    entropy = hashlib.sha256(b"crypto-forensics-lab mnemonic demo").digest()[:16]
    words = mnemonic_from_entropy(entropy)
    pos_a, pos_b, pos_c = POSITIONS
    measured = []
    for s in range(slices):
        damaged = list(words)
        damaged[pos_a] = WORDS[s]  # fix the first missing word
        damaged[pos_b] = damaged[pos_c] = "?????"
        known = list(damaged)
        known[pos_b] = known[pos_c] = WORDS[0]
        survivors, dt = timed(stage_a_fast, damaged, pos_b, pos_c, known)
        measured.append({"slice": s, "survivors": len(survivors),
                         "seconds": round(dt, 1)})
    avg_seconds = sum(m["seconds"] for m in measured) / len(measured)
    avg_survivors = sum(m["survivors"] for m in measured) / len(measured)
    return {
        "positions": POSITIONS,
        "measured_slices": measured,
        "total_slices": 2048,
        "stage_a_total_hours": round(2048 * avg_seconds / 3600, 1),
        "stage_b_survivors_total": int(2048 * avg_survivors),
        "verdict": "impractical for this workbench; the honest "
                   "deliverable is this measurement",
    }
