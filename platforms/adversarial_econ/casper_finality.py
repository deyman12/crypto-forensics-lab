"""Casper FFG finality: justify, then finalize.

Checkpoints are justified when 2/3 of stake votes for
them, finalized when the next checkpoint is justified
on top. Two conflicting finalized checkpoints imply
at least 1/3 of stake equivocated and is slashable -
accountable safety. Liveness needs 2/3 online;
below that the chain stalls but never forks finalized
history.
"""


class FinalityGadget:
    def __init__(self, total_stake: int):
        self.total = total_stake
        self.votes = {}
        self.justified = {0}
        self.finalized = {0}

    def vote(self, checkpoint: int, stake: int,
             source: int):
        self.votes.setdefault(checkpoint, 0)
        if source in self.justified:
            self.votes[checkpoint] += stake
        if self.votes[checkpoint] * 3 >= self.total * 2:
            self.justified.add(checkpoint)
            if checkpoint - 1 in self.justified:
                self.finalized.add(checkpoint - 1)


def casper_demo() -> dict:
    gadget = FinalityGadget(total_stake=300)
    gadget.vote(1, 200, source=0)   # exactly 2/3
    justified_1 = 1 in gadget.justified
    gadget.vote(2, 210, source=1)
    finalized_1 = 1 in gadget.finalized
    # insufficient stake cannot justify
    gadget2 = FinalityGadget(total_stake=300)
    gadget2.vote(1, 199, source=0)
    return {
        "two_thirds_justifies": justified_1,
        "next_checkpoint_finalizes": finalized_1,
        "below_two_thirds_stalls":
            1 not in gadget2.justified,
        "accountable_safety_fraction": "1/3",
    }
