"""Single-slot finality: finalize every block, pay in signatures.

Today finality takes ~2 epochs because committees
rotate. SSF has all validators attest every slot,
finalizing each block - but a million validators
signing every 12 seconds strains aggregation and
bandwidth, pushing toward larger minimum stakes and
fewer validators: finality speed versus
decentralization.
"""


def signature_load(validators: int, slot_seconds: int = 12):
    return validators / slot_seconds


def ssf_demo() -> dict:
    current = 1_000_000
    reduced = 100_000
    return {
        "current_validators": current,
        "sigs_per_second_current": round(
            signature_load(current)),
        "sigs_per_second_reduced_set": round(
            signature_load(reduced)),
        "finality_today_epochs": 2,
        "finality_ssf_slots": 1,
    }


def ssf_latency_demo() -> dict:
    """Latency comparison: 2-epoch finality vs SSF,
    and the attestation load SSF demands."""
    validators = 1_000_000
    return {
        "validators": validators,
        "current_finality_minutes": 64 * 12 // 60,
        "ssf_finality_seconds": 12,
        "finality_speedup": 64,
        "current_attestations_per_slot": validators // 32,
        "ssf_attestations_per_slot": validators,
        "ssf_attestation_bitfield_kb": validators // 8 // 1024,
        "reorg_window_after_ssf": "zero slots",
    }
