"""Stealth address UX: one-time addresses the recipient can find.

EIP-5564 stealth addresses give every payment a
fresh one-time address: the sender derives it from
the recipient's stealth meta-address plus an
ephemeral key, and the recipient scans with a view
key to find payments meant for them. The UX
challenge is scanning cost - view tags let the
recipient filter 99% of foreign payments without
doing a full key derivation for each one.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_mul


def _scalar(data: bytes) -> int:
    return int.from_bytes(
        hashlib.sha256(data).digest(), "big") % N


def stealth_address_ux_demo() -> dict:
    # recipient: spending key + viewing key
    spend_private = secrets.randbelow(N - 1) + 1
    view_private = secrets.randbelow(N - 1) + 1
    spend_public = point_mul(spend_private, G)
    view_public = point_mul(view_private, G)
    # sender: ephemeral key, shared secret, stealth key
    ephemeral = secrets.randbelow(N - 1) + 1
    ephemeral_public = point_mul(ephemeral, G)
    shared = point_mul(ephemeral, view_public)
    shared_secret = _scalar(
        shared[0].to_bytes(32, "big"))
    stealth_public = point_mul(
        (spend_private + shared_secret) % N, G)
    # recipient scans: recompute shared secret from
    # the ephemeral public key and the view key
    scan_shared = point_mul(view_private, ephemeral_public)
    scan_secret = _scalar(
        scan_shared[0].to_bytes(32, "big"))
    found = scan_secret == shared_secret
    # view tag: first byte of the shared secret lets
    # the recipient skip most foreign payments
    view_tag = shared_secret.to_bytes(32, "big")[0]
    foreign = [secrets.token_bytes(32)[0] for _ in range(1000)]
    filtered = sum(1 for tag in foreign if tag == view_tag)
    return {
        "stealth_address_found": found,
        "stealth_key_matches": stealth_public == point_mul(
            (spend_private + scan_secret) % N, G),
        "view_tag_bytes": 1,
        "foreign_payments_checked": 1000,
        "foreign_payments_passing_filter": filtered,
        "filter_rate": round(1 - filtered / 1000, 3),
    }
