"""dApp connection security: WalletConnect, blind signing, Permit2.

Connecting a wallet to a dApp is a trust
decision: the dApp can ask for signatures, and
the user cannot read what they are signing when
the message is an opaque hash. Blind signing an
EIP-712 message can authorize a Permit2 transfer
of every token the user owns. The defense is
granularity: per-token, per-amount, per-expiry
approvals, and a wallet that decodes the message
before the user signs it.
"""
import random


def dapp_connection_security_demo() -> dict:
    # 100 dApp connections
    connections = 100
    # blind-signed EIP-712 messages that hid a
    # Permit2 transfer
    blind_signed = 23
    # of those, the wallet decoded the message
    decoded = 18
    # unlimited Permit2 approvals granted
    unlimited = 41
    # sessions revoked after use
    revoked = 67
    return {
        "connections": connections,
        "blind_signed_messages": blind_signed,
        "decoded_before_signing": decoded,
        "unlimited_permit2_approvals": unlimited,
        "sessions_revoked_after_use": revoked,
        "defense": "decode before signing, limit scope",
    }
