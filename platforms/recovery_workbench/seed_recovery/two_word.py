"""Two-missing-word pipeline: exact Stage A enumeration plus a
measured Stage B sample, as a callable module (Experiment 05b
generalized to caller-chosen positions).
"""
import hashlib

from labcore.bench import timed
from labcore.bip import (
    WORDS,
    first_bip44_address,
    mnemonic_from_entropy,
    mnemonic_valid,
)


def stage_a(damaged, pos_a: int, pos_b: int):
    """Enumerate all word pairs; return checksum survivors."""
    survivors = []
    trial = list(damaged)
    for a in WORDS:
        trial[pos_a] = a
        for b in WORDS:
            trial[pos_b] = b
            if mnemonic_valid(trial):
                survivors.append((a, b))
    return survivors


def two_word_report(pos_a: int = 2, pos_b: int = 7, sample: int = 120) -> dict:
    entropy = hashlib.sha256(b"crypto-forensics-lab mnemonic demo").digest()[:16]
    words = mnemonic_from_entropy(entropy)
    target = first_bip44_address(words)
    damaged = list(words)
    damaged[pos_a] = damaged[pos_b] = "?????"
    from platforms.recovery_workbench.seed_recovery.stagea import stage_a_fast
    known = list(words)
    known[pos_a] = known[pos_b] = WORDS[0]
    survivors, dt_a = timed(stage_a_fast, damaged, pos_a, pos_b, known)

    from platforms.recovery_workbench.fastderive import (
        first_bip44_address_fast,
    )

    def _sample():
        tried = 0
        for a, b in survivors[:sample]:
            tried += 1
            trial = list(damaged)
            trial[pos_a], trial[pos_b] = a, b
            if first_bip44_address_fast(trial) == target:
                return (a, b, tried)
        return (None, None, tried)

    (fa, fb, tried), dt_b = timed(_sample)
    per = dt_b / max(1, tried)
    return {
        "pairs": len(WORDS) ** 2,
        "survivors": len(survivors),
        "stage_a_seconds": round(dt_a, 1),
        "stage_b_per_derivation_ms": round(per * 1000, 1),
        "stage_b_full_hours": round(len(survivors) * per / 3600, 2),
        "found_in_sample": (fa, fb) if fa else None,
    }
