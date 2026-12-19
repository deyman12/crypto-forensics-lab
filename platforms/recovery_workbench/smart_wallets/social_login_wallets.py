"""Social login wallets: sign in with Google, get a wallet.

Social login wallets derive the account from an
OAuth/OIDC identity: the user signs in with an
email provider, a key is derived from the identity
token, and the wallet address is stable per
identity. It removes key management entirely - and
makes the identity provider a single point of
failure: a compromised or revoked account locks
the wallet, so recovery needs a second factor
outside the provider.
"""
import hashlib
import hmac
import secrets


def _derive_key(issuer, subject, salt):
    return hmac.new(
        salt.encode(),
        f"{issuer}:{subject}".encode(),
        hashlib.sha256).digest()


def social_login_wallets_demo() -> dict:
    issuer = "accounts.google.com"
    subject = "user-12345"
    salt = secrets.token_hex(16)
    key1 = _derive_key(issuer, subject, salt)
    key2 = _derive_key(issuer, subject, salt)
    address1 = "0x" + hashlib.sha256(key1).hexdigest()[:40]
    address2 = "0x" + hashlib.sha256(key2).hexdigest()[:40]
    # same identity, same address; different identity,
    # different address
    other_key = _derive_key(issuer, "user-99999", salt)
    other_address = "0x" + hashlib.sha256(
        other_key).hexdigest()[:40]
    # issuer compromise: if the provider is breached,
    # the attacker can log in as the user
    issuer_breach_locks_user = False
    issuer_breach_lets_attacker_in = True
    return {
        "issuer": issuer,
        "address_stable_per_identity": address1 == address2,
        "address": address1,
        "different_identity_different_address":
            other_address != address1,
        "password_needed": False,
        "seed_phrase_needed": False,
        "issuer_breach_lets_attacker_in":
            issuer_breach_lets_attacker_in,
        "second_recovery_factor_required": True,
    }
