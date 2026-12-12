"""Post-quantum Bitcoin migration: exposure and capacity.

Shor's algorithm breaks ECDLP, so any exposed secp256k1
public key becomes spendable by a cryptographically
relevant quantum computer. Hash-protected outputs
(P2PKH/P2WPKH never spent from) reveal the key only at
spend time. Grover only halves hash security, so
SHA-256 commitments stay sound at 128-bit level.

This module models (a) which output classes are exposed
today, (b) what post-quantum signatures do to block
capacity, and (c) a phased migration: new PQ output
type, wallet migration window, then a sunset decision
for exposed legacy outputs. Figures are a model with
stated assumptions, not chain measurements.
"""

# signature + public key sizes, bytes
SCHEMES = {
    "ECDSA (current)": {"sig": 71, "pubkey": 33},
    "Schnorr (current)": {"sig": 64, "pubkey": 32},
    "ML-DSA-65": {"sig": 3309, "pubkey": 1952},
    "SLH-DSA-128s": {"sig": 7856, "pubkey": 32},
    "SLH-DSA-128f": {"sig": 17088, "pubkey": 32},
}

BLOCK_VBYTES = 1_000_000
# non-witness overhead of a 1-in-2-out transaction
TX_OVERHEAD_VBYTES = 41 + 31 * 2


def input_vbytes(scheme: str) -> float:
    """Witness data counts at 1/4 weight."""
    sizes = SCHEMES[scheme]
    witness = sizes["sig"] + sizes["pubkey"] + 2
    return 41 + witness / 4


def tx_per_block(scheme: str) -> int:
    return int(BLOCK_VBYTES //
               (TX_OVERHEAD_VBYTES + input_vbytes(scheme)))


def capacity_table():
    return {scheme: tx_per_block(scheme)
            for scheme in SCHEMES}


EXPOSURE_CLASSES = [
    ("P2PK (early coinbase)", True,
     "public key on chain since mining"),
    ("Reused P2PKH/P2WPKH", True,
     "key revealed at first spend, reused after"),
    ("Taproot key-path", True,
     "output key is a tweaked public key, visible"),
    ("Unspent P2PKH/P2WPKH", False,
     "only hash visible until spend"),
    ("P2SH/P2WSH unspent", False,
     "only script hash visible until spend"),
]


def migration_phases():
    return [
        ("1. PQ output type",
         "soft-fork a witness version with ML-DSA and/or "
         "SLH-DSA verification; wallets ship support"),
        ("2. Migration window",
         "users move coins from exposed outputs; "
         "hash-protected outputs migrate at leisure, "
         "exposed ones first"),
        ("3. Mempool race defense",
         "during transition, spends from exposed keys "
         "race a quantum attacker who sees the key in "
         "the mempool; commit-reveal or short windows "
         "mitigate"),
        ("4. Sunset decision",
         "governance choice: freeze remaining exposed "
         "legacy outputs after a deadline, or leave "
         "them as a quantum bounty; dormant exposed "
         "coins are the contested case"),
    ]


def pq_migration_demo() -> dict:
    table = capacity_table()
    exposed = [name for name, is_exposed, _ in
               EXPOSURE_CLASSES if is_exposed]
    return {
        "exposed_output_classes": exposed,
        "tx_per_block": table,
        "ml_dsa_capacity_ratio":
            round(table["ML-DSA-65"] /
                  table["Schnorr (current)"], 3),
        "slh_dsa_capacity_ratio":
            round(table["SLH-DSA-128s"] /
                  table["Schnorr (current)"], 3),
        "grover_sha256_security_bits": 128,
        "migration_phases": len(migration_phases()),
    }
