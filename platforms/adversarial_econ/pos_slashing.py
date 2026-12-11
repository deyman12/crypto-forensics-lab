"""Proof-of-stake slashing: attributable faults cost stake.

Nothing-at-stake is solved by making equivocation
provable and expensive: double-signing two blocks at
one height, or surround votes (one vote spanning
another), are slashable offenses anyone can submit
evidence for. Honest mistakes in one vote are not
punished - only contradictory signed statements.
"""


class Vote:
    def __init__(self, validator: str, source: int,
                 target: int, block: str):
        self.validator = validator
        self.source = source
        self.target = target
        self.block = block


def is_double_vote(a: Vote, b: Vote) -> bool:
    return (a.validator == b.validator
            and a.target == b.target
            and a.block != b.block)


def is_surround_vote(a: Vote, b: Vote) -> bool:
    if a.validator != b.validator:
        return False
    return ((a.source < b.source and b.target < a.target)
            or (b.source < a.source
                and a.target < b.target))


def slashing_demo() -> dict:
    double_a = Vote("val1", 10, 11, "blockA")
    double_b = Vote("val1", 10, 11, "blockB")
    surround_a = Vote("val2", 10, 13, "blockC")
    surround_b = Vote("val2", 11, 12, "blockD")
    honest_a = Vote("val3", 10, 11, "blockE")
    honest_b = Vote("val3", 11, 12, "blockF")
    return {
        "double_vote_slashable":
            is_double_vote(double_a, double_b),
        "surround_vote_slashable":
            is_surround_vote(surround_a, surround_b),
        "honest_sequence_safe":
            not is_double_vote(honest_a, honest_b)
            and not is_surround_vote(honest_a, honest_b),
    }
