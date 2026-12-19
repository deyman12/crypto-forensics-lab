#!/usr/bin/env python3
"""Full two-word Stage B execution (long-running).

Runs the complete Stage B of the lab's two-word demo wallet:
all ~262k checksum survivors derived through the parallel
pipeline until the planted pair is found. Writes progress to
a JSON status file so the run can be monitored and its result
verified afterwards. Executed as a background job - at the
measured parallel rate (~175 derivations/s) the full sweep
takes on the order of 25 minutes.
"""
import hashlib
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from labcore.bip import WORDS, first_bip44_address, mnemonic_from_entropy  # noqa: E402
from platforms.recovery_workbench.seed_recovery.stagea import stage_a_fast  # noqa: E402
from platforms.recovery_workbench.seed_recovery.stageb_parallel import (  # noqa: E402
    stage_b_parallel,
)

STATUS = Path(__file__).resolve().parents[2] / "full_stageb_status.json"
POS_A, POS_B = 2, 7


def main():
    words = mnemonic_from_entropy(
        hashlib.sha256(b"crypto-forensics-lab mnemonic demo").digest()[:16])
    target = first_bip44_address(words)
    damaged = list(words)
    damaged[POS_A] = damaged[POS_B] = "?????"
    known = list(words)
    known[POS_A] = known[POS_B] = WORDS[0]
    survivors = stage_a_fast(damaged, POS_A, POS_B, known)
    STATUS.write_text(json.dumps(
        {"stage": "B", "survivors": len(survivors),
         "started": time.time(), "found": None}))
    t0 = time.time()
    found = stage_b_parallel(survivors, damaged, POS_A, POS_B,
                             target, workers=2)
    result = {"stage": "done", "survivors": len(survivors),
              "found": list(found[:2]) if found else None,
              "survivor_index": found[2] if found else None,
              "correct": bool(found) and found[0] == words[POS_A]
              and found[1] == words[POS_B],
              "elapsed_seconds": round(time.time() - t0, 1)}
    STATUS.write_text(json.dumps(result))
    print(json.dumps(result))


if __name__ == "__main__":
    main()
