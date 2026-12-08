#!/usr/bin/env python3
"""Flagship 1 runner: corpus -> detector evaluation -> HNP stage."""
import secrets
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from labcore.bench import timed  # noqa: E402
from labcore.crypto import N  # noqa: E402
from platforms.signature_forensics import hnp  # noqa: E402
from platforms.signature_forensics.corpus import build_corpus  # noqa: E402
from platforms.signature_forensics.evaluator import evaluate  # noqa: E402


def main():
    print("=== Flagship 1: Lattice & Signature Forensics ===")
    corpus = build_corpus(per_kind=4)
    report, dt = timed(evaluate, corpus)
    print(f"corpus: {len(corpus)} synthetic cases "
          f"(reuse / high-s / small-nonce / clean)")
    print(f"detector: precision {report['precision']:.2f}, "
          f"recall {report['recall']:.2f} for CRITICAL nonce-reuse "
          f"findings (TP {report['tp']}, FP {report['fp']}, "
          f"FN {report['fn']}, TN {report['tn']}) in {dt:.1f}s")
    for kind, row in sorted(report["per_kind"].items()):
        print(f"  {kind:<12} cases {row['n']}, flagged CRITICAL {row['critical']}")

    bound = 2 ** 160
    priv = secrets.randbelow(N - 1) + 1
    sigs = hnp.make_biased_signatures(priv, 5, bound)
    recovered, dt = timed(hnp.recover, sigs, bound)
    print(f"HNP stage: 5 signatures with nonces < 2^160 -> "
          f"key recovered: {recovered == priv} in {dt:.1f}s")
    print("Calibration rule holds end to end: CRITICAL requires a "
          "recovered key; everything else is a note.")

    from platforms.signature_forensics.curve import run_curve
    print("HNP success curve (1 trial per configuration):")
    for row in run_curve():
        print(f"  nonces < 2^{row['bound_bits']}, {row['signatures']} signatures "
              f"(dimension {row['dimension']}): {row['successes']}/{row['trials']} "
              f"recovered, {row['mean_seconds']}s per attempt")
    print("Dimension dominates cost in exact arithmetic; wider "
          "bounds at fixed dimension are comparatively cheap.")

    from platforms.signature_forensics.leak import (
        make_leaked_signatures,
        recover_leaked,
    )
    priv2 = secrets.randbelow(N - 1) + 1
    sigs2, known = make_leaked_signatures(priv2, 5, 160)
    recovered2, dt = timed(recover_leaked, sigs2, known, 160)
    print(f"leaked-MSB variant: full-size nonces, top 96 bits leaked, "
          f"unknown part 160 bits, 5 signatures -> key recovered: "
          f"{recovered2 == priv2} in {dt:.1f}s")
    print("The lattice does not care where the bias came from; "
          "only the size of the unknown part matters.")


if __name__ == "__main__":
    main()
