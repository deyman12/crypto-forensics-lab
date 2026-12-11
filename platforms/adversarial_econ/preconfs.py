"""Preconfirmations: bonded promises of inclusion.

A proposer (or gateway) signs a promise that a
transaction will be included in a specific slot,
backed by slashable collateral. Users get fast soft
finality; breaking the promise is attributable and
expensive. The bond must exceed the profit from
reordering or censoring the promised transaction.
"""


class Preconf:
    def __init__(self, tx: str, slot: int, bond: float):
        self.tx = tx
        self.slot = slot
        self.bond = bond
        self.slashed = False

    def settle(self, block_txs: list,
               block_slot: int) -> str:
        if block_slot == self.slot \
                and self.tx in block_txs:
            return "honored"
        self.slashed = True
        return "broken: bond slashed"


def preconf_demo() -> dict:
    honored = Preconf("tx-1", slot=100, bond=32.0)
    result_ok = honored.settle(["tx-1", "tx-2"], 100)
    broken = Preconf("tx-3", slot=101, bond=32.0)
    result_bad = broken.settle(["tx-9"], 101)
    return {
        "honored_promise": result_ok == "honored",
        "broken_promise_slashed": broken.slashed,
        "bond_eth": 32.0,
    }
