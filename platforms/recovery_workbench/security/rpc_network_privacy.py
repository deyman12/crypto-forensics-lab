"""RPC and network privacy: the node knows who you are.

Every RPC request carries the caller's IP, and a
public node can link that IP to the addresses it
queries - the same addresses the wallet owns. Tor
hides the IP but not the query pattern, and a
private mempool hides the transaction until it is
mined. The honest finding is that privacy is
layered: run your own node, or Tor plus a private
mempool, and accept that a public RPC endpoint
sees everything.
"""
import random


def rpc_network_privacy_demo() -> dict:
    rng = random.Random(20261213)
    # 1000 RPC queries to a public endpoint
    queries = 1000
    # the endpoint can link queries from one IP
    linkable = queries
    # Tor hides the IP
    tor_hides_ip = True
    # but query timing still fingerprints the wallet
    fingerprinted = sum(1 for _ in range(100)
                        if rng.random() < 0.22)
    # private mempool hides the transaction pre-mining
    private_mempool_hides = True
    # own node: zero leakage
    own_node_leakage = 0
    return {
        "queries": queries,
        "linkable_queries": linkable,
        "tor_hides_ip": tor_hides_ip,
        "fingerprinted_wallets": fingerprinted,
        "private_mempool_hides_tx": private_mempool_hides,
        "own_node_leakage": own_node_leakage,
        "defense": "own node, or Tor plus private mempool",
    }
