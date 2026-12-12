"""Multisig coordination: 2-of-3 signing without a trusted coordinator.

Three parties hold keys; any two must sign. The
coordinator collects xpubs, builds the transaction,
distributes the PSBT, collects partial signatures,
and broadcasts once the quorum is reached. The
coordinator never holds a key, so a compromised
coordinator can delay or censor but cannot steal -
and the parties can verify the transaction
independently before signing.
"""
import hashlib
import random
import secrets


def multisig_coordination_demo() -> dict:
    rng = random.Random(20261213)
    parties = 3
    quorum = 2
    # each party shares its xpub (public only)
    xpubs = [hashlib.sha256(
        f"party-{i}-xpub".encode()).hexdigest()[:16]
        for i in range(parties)]
    # coordinator builds the PSBT and sends it out
    psbt_id = secrets.token_hex(8)
    # parties sign independently; each verifies the
    # transaction before signing (95% do)
    signers = []
    for i in range(parties):
        verifies = rng.random() < 0.95
        if verifies and len(signers) < quorum:
            signers.append(i)
    quorum_reached = len(signers) >= quorum
    # a compromised coordinator can censor, not steal
    coordinator_can_steal = False
    # one party offline: the other two still sign
    offline_party = 2
    available = [i for i in range(parties)
                 if i != offline_party]
    offline_quorum = len(available) >= quorum
    return {
        "parties": parties,
        "quorum": quorum,
        "xpubs_shared": len(xpubs),
        "psbt_id": psbt_id,
        "signers": signers,
        "quorum_reached": quorum_reached,
        "coordinator_can_steal": coordinator_can_steal,
        "quorum_with_one_party_offline": offline_quorum,
    }
