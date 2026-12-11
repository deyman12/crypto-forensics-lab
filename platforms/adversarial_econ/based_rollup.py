"""Based rollups: L1 proposers sequence L2 blocks.

Instead of a centralized sequencer, the rollup's
ordering is driven by Ethereum proposers - inheriting
L1 decentralization and liveness, enabling atomic
L1-L2 composability, at the cost of 12-second slot
latency that preconfirmations (next module) paper
over. Centralized sequencers are fast but censor and
extract.
"""


def sequencer_properties(kind: str) -> dict:
    table = {
        "centralized": {
            "latency_ms": 250,
            "censorship_resistant": False,
            "atomic_l1_composability": False,
        },
        "based": {
            "latency_ms": 12000,
            "censorship_resistant": True,
            "atomic_l1_composability": True,
        },
    }
    return table[kind]


def based_demo() -> dict:
    central = sequencer_properties("centralized")
    based = sequencer_properties("based")
    return {
        "centralized_latency_ms": central["latency_ms"],
        "based_latency_ms": based["latency_ms"],
        "based_censorship_resistant":
            based["censorship_resistant"],
        "based_atomic_composability":
            based["atomic_l1_composability"],
    }
