"""PSBT roles: creator, updater, signer, combiner,
finalizer, extractor.

BIP174 splits transaction construction into roles so
that parties who never share keys - or even trust each
other - can collaborate: a creator builds the unsigned
transaction, updaters attach UTXO data, each signer
adds partial signatures for the inputs they control, a
combiner merges PSBTs from parallel signers, a
finalizer assembles witnesses once thresholds are met,
and an extractor produces the network transaction. The
security property is separation: a signer sees exactly
what they are signing, and no role needs another's
secrets. This module models the workflow for a 2-of-3
multisig input with structural PSBT dictionaries.
"""
import copy


def create_psbt(unsigned_tx: bytes, input_count: int) -> dict:
    return {
        "unsigned_tx": unsigned_tx,
        "inputs": [{} for _ in range(input_count)],
        "outputs": [{}],
    }


def update_input(psbt: dict, index: int,
                 witness_utxo: dict, redeem_script: bytes):
    psbt["inputs"][index]["witness_utxo"] = witness_utxo
    psbt["inputs"][index]["redeem_script"] = redeem_script
    return psbt


def sign_input(psbt: dict, index: int, pubkey: bytes,
               signature: bytes) -> dict:
    """A signer works on their own copy; the original is
    untouched, which is what makes parallel signing safe."""
    signed = copy.deepcopy(psbt)
    signed["inputs"][index].setdefault(
        "partial_sigs", {})[pubkey] = signature
    return signed


def combine(psbts: list) -> dict:
    if len({p["unsigned_tx"] for p in psbts}) != 1:
        raise ValueError("PSBTs for different transactions")
    merged = copy.deepcopy(psbts[0])
    for other in psbts[1:]:
        for i, inp in enumerate(other["inputs"]):
            for key, value in inp.items():
                if key == "partial_sigs":
                    merged["inputs"][i].setdefault(
                        "partial_sigs", {}).update(value)
                else:
                    merged["inputs"][i][key] = value
    return merged


def finalize(psbt: dict, threshold: int) -> dict:
    finalized = copy.deepcopy(psbt)
    for inp in finalized["inputs"]:
        sigs = inp.get("partial_sigs", {})
        if len(sigs) < threshold:
            raise ValueError(
                f"only {len(sigs)} of {threshold} signatures")
        # witness: OP_0 dummy for CHECKMULTISIG, then the
        # signatures in pubkey order, then redeem script
        witness = [b""] + [sigs[pk] for pk in sorted(sigs)] \
            + [inp["redeem_script"]]
        inp["final_witness"] = witness
        del inp["partial_sigs"]
    return finalized


def psbt_roles_demo() -> dict:
    base = create_psbt(b"\x02\x00\x00\x00unsigned", 1)
    update_input(base, 0, {"value": 100000},
                 b"redeem-2-of-3")
    alice = sign_input(base, 0, b"\x02alice", b"sig-a")
    bob = sign_input(base, 0, b"\x03bob", b"sig-b")
    # original untouched by signers
    original_clean = "partial_sigs" not in base["inputs"][0]
    merged = combine([alice, bob])
    sig_count = len(merged["inputs"][0]["partial_sigs"])
    finalized = finalize(merged, threshold=2)
    witness = finalized["inputs"][0]["final_witness"]
    # one signature is not enough
    try:
        finalize(alice, threshold=2)
        under_signed_rejected = False
    except ValueError:
        under_signed_rejected = True
    # mismatched transactions refuse to combine
    other = create_psbt(b"different", 1)
    try:
        combine([alice, other])
        mismatch_rejected = False
    except ValueError:
        mismatch_rejected = True
    return {
        "original_untouched": original_clean,
        "combined_signatures": sig_count,
        "witness_items": len(witness),
        "witness_starts_dummy": witness[0] == b"",
        "under_signed_rejected": under_signed_rejected,
        "mismatch_rejected": mismatch_rejected,
    }
