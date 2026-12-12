"""Finality gadgets: Casper FFG justification and finalization.

Validators attest to checkpoints; a checkpoint is
justified when 2/3 of stake attests to it as a target
from a justified source, and finalized when its child
is also justified. Finalizing two conflicting
checkpoints at the same height is slashable - the
accountable safety that separates finality gadgets
from Nakamoto confirmation counting.
"""
import hashlib
import secrets

VALIDATORS = 12
QUORUM = 8  # 2/3 of 12


class Checkpoint:
    def __init__(self, epoch, block_hash):
        self.epoch = epoch
        self.block_hash = block_hash


class FinalityGadget:
    def __init__(self):
        self.justified = {}
        self.finalized = {}
        self.slashable = []

    def attest(self, source_epoch, target_epoch,
               validator_indices):
        """Attestation from source to target checkpoint."""
        if source_epoch not in self.justified and \
                source_epoch != 0:
            return False, "source not justified"
        if len(set(validator_indices)) < QUORUM:
            return False, "insufficient attestations"
        self.justified[target_epoch] = target_epoch
        # finalization: source justified and target
        # justified in the next epoch
        if target_epoch == source_epoch + 1:
            self.finalized[source_epoch] = source_epoch
        return True, "justified"

    def detect_double_finalization(self, attestations):
        """Same validator finalizing two checkpoints at
        the same height on different chains."""
        seen = {}
        for validator, epoch, block_hash in attestations:
            key = (validator, epoch)
            if key in seen and seen[key] != block_hash:
                self.slashable.append(validator)
                return True
            seen[key] = block_hash
        return False


def finality_demo() -> dict:
    gadget = FinalityGadget()
    gadget.justified[0] = 0  # genesis justified
    justified1, _ = gadget.attest(0, 1, list(range(8)))
    justified2, _ = gadget.attest(1, 2, list(range(8)))
    under_quorum, _ = gadget.attest(2, 3, list(range(7)))
    # conflicting finalization by validator 3
    conflict = gadget.detect_double_finalization([
        (3, 2, b"block-A"), (3, 2, b"block-B")])
    return {
        "validators": VALIDATORS,
        "quorum": QUORUM,
        "epoch1_justified": justified1,
        "epoch0_finalized": 0 in gadget.finalized,
        "epoch2_justified": justified2,
        "under_quorum_rejected": not under_quorum,
        "conflicting_finalization_slashable": conflict,
        "slashable_validators": gadget.slashable,
    }
