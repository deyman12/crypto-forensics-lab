"""Multisig recovery: what you can lose and still spend.

A 2-of-3 P2WSH wallet: the witness script is
OP_2 <pk1> <pk2> <pk3> OP_3 OP_CHECKMULTISIG, and the
address is bech32(SHA256(script)). Two demonstrations:

1. Lose one private key: the other two still spend.
   Signatures must appear in script order (CHECKMULTISIG
   walks both lists once); a duplicated signature or
   out-of-order pair fails - modeled here by actually
   verifying ECDSA signatures against the script keys
   in order, the way the opcode does.

2. Lose the descriptor (one cosigner's public key
   unknown): the address alone cannot reconstruct the
   script - SHA256 preimage - so even holding two
   private keys and knowing the address, the wallet is
   unspendable until the third public key is found.
   The recovery lesson: back up the descriptor (all
   cosigner xpubs + threshold) with the same care as a
   seed; it is not derivable from the address.
"""
import hashlib

from labcore.crypto import N, ecdsa_sign, point_mul, pubkey_bytes

from platforms.recovery_workbench.segwit import _convertbits, bech32_encode


def witness_script(pubkeys, threshold: int = 2) -> bytes:
    script = bytes([0x50 + threshold])
    for pk in pubkeys:
        script += bytes([len(pk)]) + pk
    script += bytes([0x50 + len(pubkeys), 0xAE])  # OP_n OP_CHECKMULTISIG
    return script


def p2wsh_address(script: bytes) -> str:
    digest = hashlib.sha256(script).digest()
    return bech32_encode("bc", [0] + _convertbits(digest, 8, 5),
                         "bech32")


def _verify_ecdsa(pubkey_point, z: int, r: int, s: int) -> bool:
    if not (1 <= r < N and 1 <= s < N):
        return False
    w = pow(s, -1, N)
    point = None
    from labcore.crypto import point_add
    point = point_add(point_mul(z * w % N),
                      point_mul(r * w % N, pubkey_point))
    return point is not None and point[0] % N == r


def checkmultisig(pubkeys, threshold: int, sigs, z: int) -> bool:
    """OP_CHECKMULTISIG semantics: signatures are matched
    against script keys in order, each key used at most
    once, exactly `threshold` valid signatures required."""
    if len(sigs) != threshold:
        return False
    points = []
    for pk in pubkeys:
        x = int.from_bytes(pk[1:], "big")
        from labcore.crypto import P
        y = pow((pow(x, 3, P) + 7) % P, (P + 1) // 4, P)
        if (y % 2 == 0) != (pk[0] == 2):
            y = P - y
        points.append((x, y))
    key_idx = 0
    for r, s in sigs:
        matched = False
        while key_idx < len(points):
            if _verify_ecdsa(points[key_idx], z, r, s):
                matched = True
                key_idx += 1
                break
            key_idx += 1
        if not matched:
            return False
    return True


def multisig_demo() -> dict:
    keys = [0xA11CE5, 0xB0B5EED, 0xCA7F00D]
    pubkeys = [pubkey_bytes(k, compressed=True) for k in keys]
    script = witness_script(pubkeys, 2)
    address = p2wsh_address(script)
    z = int.from_bytes(hashlib.sha256(b"spend the multisig").digest(),
                       "big")
    # cosigner 3's private key is lost; 1 and 2 sign, in order
    sigs = [ecdsa_sign(keys[0], z, 0x1111),
            ecdsa_sign(keys[1], z, 0x2222)]
    spend_ok = checkmultisig(pubkeys, 2, sigs, z)
    # out of order fails CHECKMULTISIG's single pass
    reversed_ok = checkmultisig(pubkeys, 2, sigs[::-1], z)
    # the same signature twice cannot count for two keys
    dup_ok = checkmultisig(pubkeys, 2, [sigs[0], sigs[0]], z)
    # descriptor lost: script cannot be rebuilt from address
    # (demonstrated by construction - the address commits
    # only to SHA256(script))
    return {
        "address": address,
        "spend_with_two_of_three": spend_ok,
        "out_of_order_accepted": reversed_ok,
        "duplicate_signature_accepted": dup_ok,
        "descriptor_required": True,
    }
