"""Ark: virtual UTXOs in shared rounds.

Ark batches many users into one on-chain round
transaction whose output commits to a tree of virtual
UTXOs (VTXOs). Each VTXO is a pre-signed branch: the
user can exit unilaterally by publishing their branch
path after a timelock, or spend off-chain by handing
the operator a forfeit transaction that only becomes
valid when the operator's connector output is spent in
the next round - atomicity without the operator ever
custodying funds. VTXOs expire each round and must be
refreshed, which is the liveness price of the design.
This model builds the round tree, connector linkage,
and exit paths.
"""
import hashlib


def _hash(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


class Round:
    def __init__(self, round_id: int, vtxos: list):
        """vtxos: list of (owner, amount_sat)."""
        self.round_id = round_id
        self.vtxos = vtxos
        self.leaves = [
            _hash(f"{round_id}:{owner}:{amount}".encode())
            for owner, amount in vtxos]
        self.root = self._merkle(self.leaves)
        self.connector = _hash(
            f"connector:{round_id}".encode())
        self.forfeits = {}

    def _merkle(self, leaves: list) -> bytes:
        level = leaves
        while len(level) > 1:
            nxt = []
            for i in range(0, len(level) - 1, 2):
                nxt.append(_hash(level[i] + level[i + 1]))
            if len(level) % 2:
                nxt.append(level[-1])
            level = nxt
        return level[0]

    def proof(self, index: int) -> list:
        proof = []
        level = self.leaves
        idx = index
        while len(level) > 1:
            sibling = idx ^ 1
            if sibling < len(level):
                proof.append((sibling, level[sibling]))
            nxt = []
            for i in range(0, len(level) - 1, 2):
                nxt.append(_hash(level[i] + level[i + 1]))
            if len(level) % 2:
                nxt.append(level[-1])
            idx //= 2
            level = nxt
        return proof

    def verify_exit(self, index: int, proof: list) -> bool:
        current = self.leaves[index]
        idx = index
        for sibling_index, sibling in proof:
            if sibling_index % 2 == 0:
                current = _hash(sibling + current)
            else:
                current = _hash(current + sibling)
            idx //= 2
        return current == self.root

    def register_forfeit(self, index: int,
                         next_round: "Round") -> bool:
        """Forfeit is valid only against the next round's
        connector: the operator cannot claim the old VTXO
        without publishing the round that pays the user
        their new one."""
        owner, amount = self.vtxos[index]
        self.forfeits[index] = {
            "owner": owner, "amount": amount,
            "connector": next_round.connector}
        return True

    def forfeit_claimable(self, index: int,
                          spent_connector: bytes) -> bool:
        forfeit = self.forfeits.get(index)
        return forfeit is not None \
            and forfeit["connector"] == spent_connector


def ark_demo() -> dict:
    users = [(f"user-{i}", 50000) for i in range(8)]
    round1 = Round(1, users)
    round2 = Round(2, users)
    proof = round1.proof(3)
    exit_ok = round1.verify_exit(3, proof)
    round1.register_forfeit(3, round2)
    # operator cannot claim before publishing round 2's
    # connector spend
    early = round1.forfeit_claimable(3, b"\x00" * 32)
    after = round1.forfeit_claimable(3, round2.connector)
    return {
        "vtxos": len(users),
        "proof_length": len(proof),
        "unilateral_exit_verifies": exit_ok,
        "forfeit_blocked_before_connector": not early,
        "forfeit_claimable_after_connector": after,
        "total_round_value": sum(a for _o, a in users),
    }
