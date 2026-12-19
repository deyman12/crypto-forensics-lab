"""Taproot script path (BIP341 taptree).

Flagship 4's BIP86 module covers the key path: an internal key
tweaked by its own x-coordinate. Real wallets can also commit
to fallback scripts in a Merkle tree (the taptree). This module
builds a two-leaf tree over lab CHECKSIG scripts, computes the
tweaked output key, and verifies a leaf's control block - the
proof a spender presents to use the script path.
"""
from labcore.crypto import N, point_add, point_mul

from platforms.recovery_workbench.segwit import _tagged_hash, segwit_address


def _compact_size(n: int) -> bytes:
    if n < 253:
        return bytes([n])
    return b"\xfd" + n.to_bytes(2, "little")


def checksig_script(pubkey_xonly: bytes) -> bytes:
    return b"\x20" + pubkey_xonly + b"\xac"


def tapleaf_hash(script: bytes, version=0xC0) -> bytes:
    return _tagged_hash("TapLeaf", bytes([version]) + _compact_size(len(script)) + script)


def tapnode_hash(a: bytes, b: bytes) -> bytes:
    lo, hi = (a, b) if a <= b else (b, a)
    return _tagged_hash("TapNode", lo + hi)


def _lift_x(x: int):
    from labcore.crypto import P
    y_sq = (pow(x, 3, P) + 7) % P
    y = pow(y_sq, (P + 1) // 4, P)
    if y % 2 == 1:
        y = P - y
    return (x, y)


def build_taptree(internal_priv: int, leaf_privs: list) -> dict:
    ix, iy = point_mul(internal_priv)
    if iy % 2 == 1:
        internal_priv = N - internal_priv
        ix, iy = point_mul(internal_priv)
    internal_x = ix.to_bytes(32, "big")
    scripts = [checksig_script(point_mul(p)[0].to_bytes(32, "big"))
               for p in leaf_privs]
    leaves = [tapleaf_hash(s) for s in scripts]
    root = leaves[0] if len(leaves) == 1 else tapnode_hash(leaves[0], leaves[1])
    tweak = int.from_bytes(_tagged_hash("TapTweak", internal_x + root), "big") % N
    q = point_add((ix, iy), point_mul(tweak))
    return {
        "internal_x": internal_x,
        "scripts": scripts,
        "leaves": leaves,
        "root": root,
        "output_x": q[0].to_bytes(32, "big"),
        "address": segwit_address(q[0].to_bytes(32, "big"), 1),
    }


def verify_control_block(tree: dict, leaf_index: int) -> bool:
    """Recompute the output key from the internal key, the leaf,
    and its Merkle path - exactly what a verifier does with a
    control block."""
    leaves = tree["leaves"]
    other = leaves[1 - leaf_index]
    root = tapnode_hash(leaves[leaf_index], other)
    if root != tree["root"]:
        return False
    tweak = int.from_bytes(
        _tagged_hash("TapTweak", tree["internal_x"] + root), "big") % N
    ix = int.from_bytes(tree["internal_x"], "big")
    q = point_add(_lift_x(ix), point_mul(tweak))
    return q[0].to_bytes(32, "big") == tree["output_x"]
