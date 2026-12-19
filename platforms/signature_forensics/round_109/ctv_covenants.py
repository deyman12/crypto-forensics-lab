"""CTV and CSFS covenants (BIP119 / BIP348 models).

OP_CHECKTEMPLATEVERIFY commits a coin to the hash of
a future transaction template: the only valid spend
is a transaction matching that template exactly, which
enables congestion-control trees and vaults without
pre-signing. OP_CHECKSIGFROMSTACK verifies a signature
over arbitrary stack data, enabling delegation and
oracle-style conditions. Template hashing follows the
BIP119 field selection; script execution is modeled.
"""
import hashlib
import struct


def sha256(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def template_hash(tx: dict, input_index: int = 0) -> bytes:
    """BIP119 default template hash (simplified field
    encoding, same field selection)."""
    parts = []
    parts.append(struct.pack("<i", tx["version"]))
    parts.append(struct.pack("<I", tx["locktime"]))
    if any(inp.get("script_sig") for inp in tx["inputs"]):
        parts.append(sha256(b"".join(
            inp.get("script_sig", b"")
            for inp in tx["inputs"])))
    parts.append(struct.pack("<I", len(tx["inputs"])))
    parts.append(sha256(b"".join(
        struct.pack("<I", inp["sequence"])
        for inp in tx["inputs"])))
    parts.append(struct.pack("<I", len(tx["outputs"])))
    outputs = b""
    for out in tx["outputs"]:
        outputs += struct.pack("<q", out["amount_sat"])
        outputs += bytes([len(out["script"])]) + \
            out["script"]
    parts.append(sha256(outputs))
    parts.append(struct.pack("<I", input_index))
    return sha256(b"".join(parts))


def ctv_spend_valid(committed_hash: bytes, tx: dict,
                    input_index: int = 0) -> bool:
    return template_hash(tx, input_index) == committed_hash


def congestion_tree(total_sat: int, leaves: int,
                    fee_per_tx: int = 500):
    """One CTV output expands into a tree of payouts;
    depth and total fee if fully expanded."""
    depth = (leaves - 1).bit_length()
    internal_txs = leaves - 1
    return {
        "leaves": leaves,
        "depth": depth,
        "expansion_txs": internal_txs,
        "total_fee_sat": internal_txs * fee_per_tx,
        "per_leaf_sat":
            (total_sat - internal_txs * fee_per_tx) // leaves,
    }


# --- CSFS: signature over arbitrary message -----------------

from labcore.crypto import G, N, point_add, point_mul


def schnorr_sign(secret: int, message: bytes):
    nonce = int.from_bytes(hashlib.sha256(
        b"csfs/nonce" + secret.to_bytes(32, "big") +
        message).digest(), "big") % N
    r_point = point_mul(nonce, G)
    challenge = int.from_bytes(hashlib.sha256(
        r_point[0].to_bytes(32, "big") + message).digest(),
        "big") % N
    s = (nonce + challenge * secret) % N
    return r_point, s


def csfs_verify(public, message: bytes, signature) -> bool:
    r_point, s = signature
    challenge = int.from_bytes(hashlib.sha256(
        r_point[0].to_bytes(32, "big") + message).digest(),
        "big") % N
    lhs = point_mul(s, G)
    rhs = point_add(r_point,
                    point_mul(challenge, public))
    return lhs == rhs


def ctv_demo() -> dict:
    payout_tx = {
        "version": 2, "locktime": 0,
        "inputs": [{"sequence": 0xFFFFFFFD}],
        "outputs": [
            {"amount_sat": 50000,
             "script": b"\x00\x14" + b"\x11" * 20},
            {"amount_sat": 49000,
             "script": b"\x00\x14" + b"\x22" * 20},
        ],
    }
    committed = template_hash(payout_tx)
    valid = ctv_spend_valid(committed, payout_tx)
    tampered = dict(payout_tx)
    tampered["outputs"] = [
        {"amount_sat": 99000,
         "script": b"\x00\x14" + b"\x33" * 20}]
    tampered_rejected = not ctv_spend_valid(
        committed, tampered)
    tree = congestion_tree(10_000_000, 1024)
    # CSFS delegation: oracle signs a price message
    oracle_secret = 424242
    oracle_public = point_mul(oracle_secret, G)
    price_message = b"BTC/USD above 100000 at block 900000"
    signature = schnorr_sign(oracle_secret, price_message)
    csfs_valid = csfs_verify(oracle_public, price_message,
                             signature)
    csfs_wrong = csfs_verify(
        oracle_public, b"BTC/USD above 200000", signature)
    return {
        "ctv_template_spend_valid": valid,
        "ctv_tampered_spend_rejected": tampered_rejected,
        "congestion_tree_depth": tree["depth"],
        "congestion_per_leaf_sat": tree["per_leaf_sat"],
        "csfs_oracle_signature_valid": csfs_valid,
        "csfs_wrong_message_rejected": not csfs_wrong,
    }
