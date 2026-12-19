"""BB84 quantum key distribution: eavesdropping disturbs.

Alice sends qubits in random bases (rectilinear or
diagonal), Bob measures in random bases; they keep
bits where bases matched. An intercept-resend
eavesdropper guesses bases wrong half the time and
injects ~25% errors into the sifted key - detectable
by comparing a sample, so the key is discarded.
Security rests on no-cloning and measurement
disturbance, not computational hardness.
"""
import random


def run_bb84(n: int, eavesdrop: bool,
             rng: random.Random):
    alice_bits = [rng.randrange(2) for _ in range(n)]
    alice_bases = [rng.randrange(2) for _ in range(n)]
    bob_bases = [rng.randrange(2) for _ in range(n)]
    bob_bits = []
    for i in range(n):
        bit, basis = alice_bits[i], alice_bases[i]
        if eavesdrop:
            eve_basis = rng.randrange(2)
            if eve_basis != basis:
                bit = rng.randrange(2)
                basis = eve_basis
        if bob_bases[i] == basis:
            bob_bits.append(bit)
        else:
            bob_bits.append(rng.randrange(2))
    sifted = [(alice_bits[i], bob_bits[i])
              for i in range(n)
              if alice_bases[i] == bob_bases[i]]
    errors = sum(1 for a, b in sifted if a != b)
    return len(sifted), errors


def bb84_demo() -> dict:
    rng = random.Random(42)
    sifted_clean, errors_clean = run_bb84(4000, False, rng)
    sifted_eve, errors_eve = run_bb84(4000, True, rng)
    return {
        "sifted_bits": sifted_clean,
        "clean_error_rate": errors_clean / sifted_clean,
        "eve_error_rate": round(errors_eve / sifted_eve, 3),
        "eve_detectable": errors_eve / sifted_eve > 0.11,
    }
