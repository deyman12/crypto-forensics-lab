"""Hash time-locked contracts: the two spend paths.

An HTLC locks funds to a hash and a deadline. The
receiver claims by revealing the preimage before the
timeout; the sender refunds after it. The redeem script
is a small branch:

  OP_IF
    OP_SHA256 <hash> OP_EQUALVERIFY
    <receiver pubkey> OP_CHECKSIG
  OP_ELSE
    <timeout> OP_CHECKLOCKTIMEVERIFY OP_DROP
    <sender pubkey> OP_CHECKSIG
  OP_ENDIF

This module builds that script byte-exactly (with
minimal script-number encoding for the timeout) and
evaluates both paths in a model: claim requires the
preimage and the receiver's authorization before the
deadline, refund requires the deadline to have passed.
It is the on-chain ancestor of the adaptor-signature
swap in Round 44 - same atomicity idea, but the hash
preimage is public on-chain and links the two legs.
"""
import hashlib

from labcore.crypto import pubkey_bytes


def script_number(value: int) -> bytes:
    if value == 0:
        return b""
    raw = value.to_bytes((value.bit_length() + 7) // 8,
                         "little")
    if raw[-1] & 0x80:
        raw += b"\x00"
    return raw


def _push(data: bytes) -> bytes:
    if len(data) == 0:
        return b"\x00"
    if len(data) < 0x4C:
        return bytes([len(data)]) + data
    return b"\x4c" + bytes([len(data)]) + data


def htlc_script(preimage_hash: bytes, receiver_secret: int,
                sender_secret: int, timeout: int) -> bytes:
    return (
        b"\x63"                    # OP_IF
        + b"\xa8"                  # OP_SHA256
        + _push(preimage_hash)
        + b"\x88"                  # OP_EQUALVERIFY
        + _push(pubkey_bytes(receiver_secret))
        + b"\xac"                  # OP_CHECKSIG
        + b"\x67"                  # OP_ELSE
        + _push(script_number(timeout))
        + b"\xb1\x75"              # CLTV, OP_DROP
        + _push(pubkey_bytes(sender_secret))
        + b"\xac"                  # OP_CHECKSIG
        + b"\x68"                  # OP_ENDIF
    )


def evaluate_claim(preimage: bytes, preimage_hash: bytes,
                   current_time: int, timeout: int,
                   receiver_authorized: bool) -> bool:
    return (hashlib.sha256(preimage).digest()
            == preimage_hash
            and current_time < timeout
            and receiver_authorized)


def evaluate_refund(current_time: int, timeout: int,
                    sender_authorized: bool) -> bool:
    return current_time >= timeout and sender_authorized


def htlc_demo() -> dict:
    preimage = b"atomic secret"
    digest = hashlib.sha256(preimage).digest()
    script = htlc_script(digest, receiver_secret=2,
                         sender_secret=1, timeout=800000)
    return {
        "script_len": len(script),
        "script_starts_op_if": script[0] == 0x63,
        "claim_before_timeout": evaluate_claim(
            preimage, digest, 799999, 800000, True),
        "claim_wrong_preimage": evaluate_claim(
            b"wrong", digest, 799999, 800000, True),
        "claim_after_timeout": evaluate_claim(
            preimage, digest, 800000, 800000, True),
        "refund_before_timeout": evaluate_refund(
            799999, 800000, True),
        "refund_after_timeout": evaluate_refund(
            800000, 800000, True),
        "script_number_800000": script_number(800000).hex(),
    }
