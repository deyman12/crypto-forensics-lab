"""Lightning key derivation (BOLT 3): revocation by algebra.

A Lightning channel is a sequence of commitment
transactions, each superseding the last. Old states are
revoked not by trust but by key algebra: every commitment
has a per-commitment secret, revealed when the state is
superseded. The revocation key for a commitment combines
the counterparty's revocation basepoint with that
per-commitment point, so neither party alone can compute
the revocation private key for a live state - but once
the owner reveals the per-commitment secret, the
counterparty can, and can sweep everything if the old
state is ever broadcast. Delayed and HTLC keys use the
same tweak pattern with simpler formulas.

Implemented from BOLT 3's derivation formulas; every
derived private key is verified against its public key.
"""
import hashlib

from labcore.crypto import N, point_add, point_mul, pubkey_bytes


def _sha256_int(data: bytes) -> int:
    return int.from_bytes(hashlib.sha256(data).digest(), "big")


def _pub_bytes(point) -> bytes:
    x, y = point
    return bytes([0x02 | (y & 1)]) + x.to_bytes(32, "big")


def per_commitment_point(secret: int):
    return point_mul(secret)


def derive_pubkey(basepoint, per_commitment_pt):
    """local_delayedpubkey / remote HTLC pubkey:
    basepoint + SHA256(per_commitment_point ||
    basepoint) * G."""
    tweak = _sha256_int(_pub_bytes(per_commitment_pt)
                        + _pub_bytes(basepoint))
    return point_add(basepoint, point_mul(tweak))


def derive_privkey(basepoint_secret: int, basepoint,
                   per_commitment_pt) -> int:
    """Matching private key: basepoint_secret +
    SHA256(per_commitment_point || basepoint)."""
    tweak = _sha256_int(_pub_bytes(per_commitment_pt)
                        + _pub_bytes(basepoint))
    return (basepoint_secret + tweak) % N


def revocation_pubkey(revocation_basepoint,
                      per_commitment_pt):
    """revocation_basepoint * SHA256(revocation_basepoint
    || per_commitment_point) + per_commitment_point *
    SHA256(per_commitment_point ||
    revocation_basepoint)."""
    h1 = _sha256_int(_pub_bytes(revocation_basepoint)
                     + _pub_bytes(per_commitment_pt))
    h2 = _sha256_int(_pub_bytes(per_commitment_pt)
                     + _pub_bytes(revocation_basepoint))
    return point_add(point_mul(h1, revocation_basepoint),
                     point_mul(h2, per_commitment_pt))


def revocation_privkey(revocation_basepoint_secret: int,
                       revocation_basepoint,
                       per_commitment_secret: int,
                       per_commitment_pt) -> int:
    """Computable only with BOTH secrets: the
    counterparty's revocation basepoint secret and the
    revealed per-commitment secret."""
    h1 = _sha256_int(_pub_bytes(revocation_basepoint)
                     + _pub_bytes(per_commitment_pt))
    h2 = _sha256_int(_pub_bytes(per_commitment_pt)
                     + _pub_bytes(revocation_basepoint))
    return (revocation_basepoint_secret * h1
            + per_commitment_secret * h2) % N


def lightning_keys_demo() -> dict:
    # Alice's commitment: her delayed key, Bob's revocation
    # basepoint, Alice's per-commitment secret for state 7
    alice_delayed_secret = 0xA11CE
    alice_delayed_base = point_mul(alice_delayed_secret)
    bob_revocation_secret = 0xB0B
    bob_revocation_base = point_mul(bob_revocation_secret)
    per_commitment_secret = 0xC0FFEE7
    pc_point = per_commitment_point(per_commitment_secret)

    delayed_pub = derive_pubkey(alice_delayed_base, pc_point)
    delayed_priv = derive_privkey(alice_delayed_secret,
                                  alice_delayed_base, pc_point)
    rev_pub = revocation_pubkey(bob_revocation_base, pc_point)
    rev_priv = revocation_privkey(bob_revocation_secret,
                                  bob_revocation_base,
                                  per_commitment_secret,
                                  pc_point)
    # next state: new per-commitment secret, all keys rotate
    pc2_point = per_commitment_point(0xC0FFEE8)
    rev_pub_next = revocation_pubkey(bob_revocation_base,
                                     pc2_point)
    return {
        "delayed_key_matches": point_mul(delayed_priv)
        == delayed_pub,
        "revocation_key_matches": point_mul(rev_priv)
        == rev_pub,
        "keys_rotate_per_state": rev_pub != rev_pub_next,
        "revocation_pubkey": _pub_bytes(rev_pub).hex(),
    }
