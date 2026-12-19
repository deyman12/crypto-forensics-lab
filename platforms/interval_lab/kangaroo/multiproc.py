"""Real multi-process Kangaroo over interval partitions.

Round 13 simulated parallelism in one process. This module
runs the partitions in actual worker processes (multiprocessing
pool) and measures wall time against the sequential partition
search on the same instance. The honest caveat is printed with
the result: this machine's core count bounds the speedup, and
process startup is part of the bill at lab scale.
"""
import multiprocessing as mp
import sys
import time

from labcore import ROOT

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import kangaroo_interval, make_lab_puzzle  # noqa: E402

from platforms.interval_lab.kangaroo.parallel import partition


def _work(args):
    pub, a, b, seed = args
    found, ops = kangaroo_interval(pub, a, b, seed=seed)
    return found, ops


def parallel_search_mp(bits: int = 23, workers: int = 2,
                       secret_fraction: float = 0.9) -> dict:
    """secret_fraction defaults to 0.9 (secret in the last
    partition) because that is where parallelism has something
    to prove: the sequential search must first burn a full
    unsuccessful search on every earlier partition. With the
    secret in the first partition, the sequential early exit
    wins trivially and the pool's startup cost dominates -
    also measured, in this module's first version."""
    secret, pub, lo, hi = make_lab_puzzle(bits, secret_fraction)
    parts = partition(lo, hi, workers)
    jobs = [(pub, a, b, 100 + i) for i, (a, b) in enumerate(parts)]

    t0 = time.time()
    seq_found = None
    for job in jobs:
        found, _ = _work(job)
        if found == secret:
            seq_found = found
            break
    dt_seq = time.time() - t0

    t0 = time.time()
    par_found = None
    with mp.Pool(workers) as pool:
        for found, _ in pool.imap_unordered(_work, jobs):
            if found == secret:
                par_found = found
                break
    dt_par = time.time() - t0
    return {"solved": par_found == secret == seq_found,
            "workers": workers, "bits": bits,
            "sequential_seconds": round(dt_seq, 2),
            "parallel_seconds": round(dt_par, 2),
            "speedup": round(dt_seq / dt_par, 2) if dt_par else None}
