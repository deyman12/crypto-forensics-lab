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
