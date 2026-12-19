"""Statechains: transferring a UTXO off-chain.

A statechain locks a UTXO in a 2-of-2 between the owner
and a statechain entity. Ownership transfers off-chain:
the entity co-signs a new backup transaction to the
next owner and deletes its share of the previous
owner's key material, so only the latest owner plus
the entity can spend. Each transfer extends a chain of
backup transactions with decreasing timelocks, so the
latest owner can always exit unilaterally before
earlier backups become valid. The trust assumption is
explicit: the entity must actually delete old shares
and must not collude with a previous owner - the model
below shows both the happy path and that collusion
break.
"""
import hashlib


class Statechain:
    def __init__(self, utxo: str, entity: str = "entity"):
        self.utxo = utxo
        self.entity = entity
        self.owner = None
        self.backups = []      # (owner, timelock, txid)
        self.deleted_shares = set()

    def deposit(self, owner: str, timelock: int = 1000):
        self.owner = owner
        self.backups.append(
            (owner, timelock, self._txid(owner, timelock)))

    def _txid(self, owner: str, timelock: int) -> str:
        return hashlib.sha256(
            f"{self.utxo}:{owner}:{timelock}".encode()
        ).hexdigest()[:16]

    def transfer(self, new_owner: str) -> bool:
        if self.owner is None:
            return False
        previous = self.owner
        # timelocks decrease so the newest backup is
        # valid first in a unilateral exit race
        timelock = self.backups[-1][1] - 10
        self.deleted_shares.add(previous)
        self.owner = new_owner
        self.backups.append(
            (new_owner, timelock,
             self._txid(new_owner, timelock)))
        return True

    def can_spend(self, owner: str,
                  entity_colludes_with: str = None) -> bool:
        if owner == self.owner:
            return True
        # a previous owner can only spend if the entity
        # kept (or colludes with) their deleted share
        return entity_colludes_with == owner \
            and owner in self.deleted_shares

    def exit_order(self) -> list:
        return sorted(self.backups, key=lambda b: b[1])


def statechain_demo() -> dict:
    chain = Statechain("utxo-abc")
    chain.deposit("alice")
    chain.transfer("bob")
    chain.transfer("carol")
    order = chain.exit_order()
    return {
        "transfers": len(chain.backups) - 1,
        "current_owner": chain.owner,
        "carol_can_spend": chain.can_spend("carol"),
        "alice_cannot_spend": not chain.can_spend("alice"),
        "collusion_breaks_it": chain.can_spend(
            "alice", entity_colludes_with="alice"),
        "newest_backup_first": order[0][0] == "carol",
        "timelocks_decrease": [b[1] for b in chain.backups]
        == [1000, 990, 980],
    }
