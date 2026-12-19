"""Calendar priors and frequency-ordered candidates.

Two cheap orderings that change discovery economics without
changing any generator:

1. Calendar prior: timestamp-seeded generators were not
   created uniformly over the calendar. Wallet software
   shipped in waves; a prior over creation eras (weighted by
   when the vulnerable software was actually current) lets
   the replay search plausible windows first.

2. Zipf ordering: human-chosen secrets follow a steep
   frequency law. Trying brainwallet candidates in
   frequency order instead of dictionary order finds the
   human choices - the only ones that exist - first.
"""
import math

# Relative plausibility weights for creation eras of the
# timestamp-seeded browser-wallet generation (illustrative,
# shaped by the software's deployment history).
ERA_WEIGHTS = {2011: 0.6, 2012: 1.0, 2013: 0.9, 2014: 0.7,
               2015: 0.4}


def era_order(years=range(2011, 2016)) -> list:
    return sorted(years, key=lambda y: -ERA_WEIGHTS.get(y, 0.1))


def zipf_order(candidates: list, frequencies: dict) -> list:
    """Sort candidates by descending observed frequency;
    unknown candidates keep a floor rank."""
    return sorted(candidates,
                  key=lambda c: -frequencies.get(c, 0))


def expected_rank_zipf(rank: int, s: float = 1.0,
                       vocab: int = 10000) -> float:
    """Expected guesses to reach the item at frequency rank
    `rank` under a Zipf law - the model's claim about why
    ordering matters, stated as a number."""
    harmonic = sum(1.0 / (i ** s) for i in range(1, vocab + 1))
    return rank, 1.0 / (rank ** s) / harmonic
