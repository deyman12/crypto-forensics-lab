"""Device-bound keys: non-exportable keys and attestation.

A device-bound key is generated in the secure
enclave with the non-exportable flag: it can sign
but never be read out. Attestation proves the key
was created in a genuine enclave (Apple App Attest,
Android Key Attestation, TPM). The cost is
portability: losing the device means recovery
through the backup path, and migrating to a new
device requires re-registration, not key export.
"""
import hashlib
import secrets


def device_bound_keys_demo() -> dict:
    # key generated in-enclave; only a handle and the
    # public key leave the device
    key_handle = secrets.token_hex(16)
    public_key = hashlib.sha256(
        b"device-bound-public" + key_handle.encode()
    ).hexdigest()
    # attestation: manufacturer-signed certificate
    # chain over the key properties
    attestation = {
        "key_handle": key_handle,
        "exportable": False,
        "enclave": "secure-enclave-v2",
        "attestation_valid": True,
    }
    # export attempt: the enclave refuses
    export_refused = not attestation["exportable"]
    # device loss: account recovered via backup passkey
    # (round 131, WebAuthn recovery), not via export
    return {
        "key_handle": key_handle,
        "public_key_fingerprint": public_key[:16],
        "export_refused": export_refused,
        "attestation_valid": attestation["attestation_valid"],
        "key_never_leaves_device": True,
        "migration_path": "re-register new device key",
        "recovery_path": "backup passkey",
    }
