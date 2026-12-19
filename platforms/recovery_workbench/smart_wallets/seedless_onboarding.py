"""Seedless onboarding: an account with no seed phrase to write down.

Seedless onboarding generates the key inside the
device enclave at signup and backs it up with
social recovery and a cloud-encrypted share - the
user never sees twelve words. The tradeoff is
explicit: the seed phrase was the user's
independent backup, and now recovery depends on
the recovery mechanisms working. Onboarding drops
from seven steps to three, and the failure mode
shifts from lost paper to lost recovery paths.
"""
import hashlib
import secrets


def seedless_onboarding_demo() -> dict:
    # key generated in-enclave; never displayed
    key_handle = secrets.token_hex(16)
    address = "0x" + hashlib.sha256(
        key_handle.encode()).hexdigest()[:40]
    # backup: encrypted share to cloud + 3 guardians
    cloud_share = secrets.token_bytes(32)
    guardians = ["friend-1", "friend-2", "family-1"]
    seed_phrase_shown = False
    steps_seedless = 3
    steps_seed_phrase = 7
    # failure modes: cloud backup lost AND 2 of 3
    # guardians unreachable
    cloud_lost = False
    guardians_reachable = 2
    recoverable = (not cloud_lost) or guardians_reachable >= 2
    return {
        "address": address,
        "key_handle": key_handle,
        "seed_phrase_shown": seed_phrase_shown,
        "onboarding_steps": steps_seedless,
        "seed_phrase_steps": steps_seed_phrase,
        "cloud_share_bytes": len(cloud_share),
        "guardians": len(guardians),
        "recoverable": recoverable,
    }
