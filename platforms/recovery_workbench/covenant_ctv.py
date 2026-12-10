"""Covenants with OP_CHECKTEMPLATEVERIFY (BIP119 model).

A covenant restricts how coins may be spent next, not
just who may spend them. CTV commits to a template
hash of the spending transaction - its version,
locktime, input count and sequences, output count and
outputs, and this input's index - so the only valid
spend is the pre-committed one. That enables vaults
that can only unvault to a hot wallet after a delay or
sweep to cold storage, congestion-control trees that
expand one output into many predetermined ones, and
payment pools. This module models the template hash
over the BIP119 field set and checks spends against it.
"""
import hashlib
import struct


def _sha(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def template_hash(version: int, locktime: int,
                  sequences: list, outputs: list,
                  input_index: int) -> bytes:
    """outputs: list of (value_sat, script_pubkey)."""
    preimage = struct.pack("<i", version)
    preimage += struct.pack("<I", locktime)
    preimage += struct.pack("<I", len(sequences))
    preimage += _sha(b"".join(
        struct.pack("<I", s) for s in sequences))
    preimage += struct.pack("<I", len(outputs))
    preimage += _sha(b"".join(
        struct.pack("<q", value)
        + bytes([len(script)]) + script
        for value, script in outputs))
    preimage += struct.pack("<I", input_index)
    return _sha(preimage)


def spend_matches(committed: bytes, version: int,
                  locktime: int, sequences: list,
                  outputs: list, input_index: int) -> bool:
    return template_hash(version, locktime, sequences,
                         outputs, input_index) == committed


def covenant_demo() -> dict:
    # vault unvault template: one output to the hot wallet
    hot_script = b"\x00\x14" + b"\x11" * 20
    cold_script = b"\x00\x14" + b"\x22" * 20
    outputs = [(99000, hot_script)]
    committed = template_hash(2, 0, [0xFFFFFFFD], outputs, 0)
    exact = spend_matches(committed, 2, 0, [0xFFFFFFFD],
                          outputs, 0)
    # attacker redirecting to cold-script address of
    # their choosing fails, as does skimming value
    redirected = spend_matches(
        committed, 2, 0, [0xFFFFFFFD],
        [(99000, cold_script)], 0)
    skimmed = spend_matches(
        committed, 2, 0, [0xFFFFFFFD],
        [(98000, hot_script), (1000, cold_script)], 0)
    wrong_index = spend_matches(
        committed, 2, 0, [0xFFFFFFFD], outputs, 1)
    return {
        "template_hash": committed.hex(),
        "committed_spend_matches": exact,
        "redirect_rejected": not redirected,
        "skim_rejected": not skimmed,
        "wrong_input_index_rejected": not wrong_index,
    }
