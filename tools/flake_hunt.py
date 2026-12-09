#!/usr/bin/env python3
"""Flake hunt: run the suite's probabilistic tests repeatedly
and report per-test pass rates.

Motivation (Rounds 21-22): CI's Python 3.12 job failed on
first run in two consecutive rounds and passed on rerun with
no code changes. The hunt that produced this tool ran 36
executions across the 11 most probabilistic test functions
(rounds 13-22) with zero failures - so whatever flaked is
rarer than this hunt can see, or specific to the CI runner.
The hunt stays in the repo so it can be re-run at any depth:

    python3 tools/flake_hunt.py [repeats]
"""
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

import test_lab as T  # noqa: E402

CANDIDATES = [
    "test_flagship_platforms",
    "test_flagship_round13", "test_flagship_round14",
    "test_flagship_round15", "test_flagship_round16",
    "test_flagship_round17", "test_flagship_round18",
    "test_flagship_round19", "test_flagship_round20",
    "test_flagship_round21", "test_flagship_round22",
]


def main():
    repeats = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    for name in CANDIDATES:
        fn = getattr(T, name, None)
        if fn is None:
            print(f"{name}: MISSING", flush=True)
            continue
        fails = 0
        t0 = time.time()
        for i in range(repeats):
            try:
                fn()
            except Exception:
                fails += 1
                print(f"{name} run {i}: FAIL", flush=True)
                traceback.print_exc()
        print(f"{name}: {repeats - fails}/{repeats} passed "
              f"in {time.time() - t0:.0f}s", flush=True)
    print("HUNT DONE", flush=True)


if __name__ == "__main__":
    main()
