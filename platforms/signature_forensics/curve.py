"""HNP success curve: recovery outcomes across (nonce bound,
signature count) configurations.

Measured on this machine, the naive exact-Fraction LLL (full
Gram-Schmidt recomputation per swap) is dominated by lattice
dimension (= signatures + 2): moving from 5 to 4 signatures
cuts a recovery from ~13 s to ~5 s, while widening the nonce
bound from 2^144 to 2^160 at fixed dimension changes the time
far less. Configurations above 2^176 or with 6+ signatures
push that implementation into minutes.

Correction (Round 14): the dimension wall was an artifact of
this implementation, not of the mathematics. The incremental
LLL in fastlattice.py recovers (2^160, 5) in ~0.4 s and
reaches (2^240, 17). This curve is kept as the record of the
naive implementation's scaling - and as a standing warning
that performance conclusions are implementation conclusions.
"""
import secrets

from labcore.bench import timed
from labcore.crypto import N

from . import hnp

DEFAULT_CONFIGS = ((160, 4), (144, 5), (160, 5), (128, 6))


def run_curve(configs=DEFAULT_CONFIGS, trials: int = 1) -> list:
    rows = []
    for bound_bits, m in configs:
        successes = 0
        times = []
        for t in range(trials):
            priv = secrets.randbelow(N - 1) + 1
            sigs = hnp.make_biased_signatures(
                priv, m, 2 ** bound_bits, label=f"curve-{bound_bits}-{m}-{t}")
            recovered, dt = timed(hnp.recover, sigs, 2 ** bound_bits)
            successes += int(recovered == priv)
            times.append(dt)
        rows.append({
            "bound_bits": bound_bits,
            "signatures": m,
            "dimension": m + 2,
            "successes": successes,
            "trials": trials,
            "mean_seconds": round(sum(times) / len(times), 1),
        })
    return rows
