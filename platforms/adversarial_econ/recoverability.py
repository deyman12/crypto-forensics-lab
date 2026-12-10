"""Dormant-wallet recoverability matrix.

"Dormant" is not a weakness. A wallet that has sat
untouched for a decade is recoverable by a third party
only if it was born weak - and the class of weakness
decides everything: the effective search space, the
per-candidate cost, and therefore whether recovery is
seconds, years, or fiction.

This module builds one matrix over the weakness classes
the lab has measured in earlier rounds. Per-candidate
costs are the lab's own measured rates (brainwallet
hashing, BIP39 derivation ~126/s, partial-WIF
enumeration ~420k/s, interval search by Kangaroo);
search spaces are the class parameters. Algebraic
classes (nonce reuse, polynonce) have no search space
at all - two signatures are enough, at any age.

The matrix is a model with measured parameters, not a
scan of real wallets: every row is synthetic. Its point
is the spread - roughly forty orders of magnitude
between "two signatures" and "generated correctly",
with dormancy itself contributing nothing.
"""
import math
import random

# measured per-candidate rates from earlier rounds (per core)
RATES = {
    "hash": 1_000_000,        # brainwallet SHA256 + compare
    "derive": 126,            # BIP39 seed + BIP44 leaf
    "wif": 420_000,           # partial-WIF enumeration
    "keygen": 356,            # Profanity-style seed replay
}

CLASSES = [
    # name, effective space (candidates), rate key, note
    ("nonce reuse (2 sigs)", 1, None,
     "algebra, not search; age irrelevant"),
    ("polynonce (3-4 sigs)", 1, None,
     "linear system; age irrelevant"),
    ("brainwallet, common phrase", 2 ** 20, "hash",
     "dictionary rank decides"),
    ("brainwallet, uncommon phrase", 2 ** 50, "hash",
     "still finite, unlike a real key"),
    ("timestamp seed, 1-day window", 86_400, "keygen",
     "seed = unix time"),
    ("timestamp seed, 1-year window", 31_536_000, "keygen",
     "seed = unix time"),
    ("32-bit PRNG seed (Profanity class)", 2 ** 32, "keygen",
     "measured ~3,300 core-hours"),
    ("small interval key (< 2^40)", 2 ** 20, None,
     "Kangaroo: sqrt of interval"),
    ("puzzle key 71 (hash-protected)", 2 ** 70, "hash",
     "no pubkey: full scan, negative EV"),
    ("1 missing word of 12 (own wallet)", 114, "derive",
     "checksum survivors only"),
    ("2 missing words of 12 (own wallet)", 261_955, "derive",
     "measured 29.5 min full scan"),
    ("4 missing WIF chars (own wallet)", 58 ** 4, "wif",
     "under a minute"),
    ("correctly generated key", 2 ** 128, "hash",
     "birthday bound; dormancy adds nothing"),
]


def recoverability_matrix(budget_seconds: float = 3600.0,
                          cores: int = 1) -> list:
    """Expected recovery per class at a fixed budget."""
    rows = []
    for name, space, rate_key, note in CLASSES:
        if rate_key is None and space == 1:
            seconds = 0.0
            prob = 1.0
        elif rate_key is None:  # Kangaroo ops
            seconds = space / 10_000_000  # ~10M ops/s/core est.
            prob = min(1.0, budget_seconds * cores
                       * 10_000_000 / space)
        else:
            rate = RATES[rate_key] * cores
            seconds = space / rate
            prob = min(1.0, budget_seconds * rate / space)
        rows.append({
            "class": name,
            "space_bits": round(math.log2(space), 1),
            "full_scan_seconds": seconds,
            "recovery_prob_at_budget": prob,
            "note": note,
        })
    return rows


def simulate_population(per_class: int = 200,
                        budget_seconds: float = 3600.0,
                        seed: int = 0) -> dict:
    """Synthetic dormant population: each wallet's rank in
    its class space is uniform; recovered if the budget
    reaches it. Algebraic classes always fall."""
    rng = random.Random(seed)
    out = {}
    for name, space, rate_key, _ in CLASSES:
        if space == 1:
            out[name] = 1.0
            continue
        rate = (RATES[rate_key] if rate_key else 10_000_000)
        reach = budget_seconds * rate
        recovered = sum(1 for _ in range(per_class)
                        if rng.random() * space <= reach)
        out[name] = recovered / per_class
    return out


def recoverability_demo() -> dict:
    rows = recoverability_matrix()
    sim = simulate_population()
    return {
        "budget": "1 core-hour",
        "rows": rows,
        "simulated_recovered_fraction": sim,
        "spread_orders_of_magnitude": round(
            math.log10(2 ** 128), 0),
    }
