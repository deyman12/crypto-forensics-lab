"""Quantum resource model for secp256k1 key recovery.

Shor's algorithm solves the elliptic-curve discrete log
in polynomial time; the question is constants. The
reference point in the literature (Roetteler et al.,
2017) puts a 256-bit ECC discrete log at roughly 2,330
logical qubits and ~1.26e8 Toffoli gates. Later work
trades qubits for gates in both directions, but the
order of magnitude has been stable: a few thousand
logical qubits, around 10^8 Toffoli-class operations.

Logical is not physical. Under surface-code assumptions
at physical error rates around 1e-3, one logical qubit
costs on the order of 1,000 physical qubits, so the
machine is a few million physical qubits, and the
runtime is set by the logical clock: 10^8 sequential
Toffoli layers at a 1 microsecond logical cycle is
about 100 seconds of pure gate time - the real cost is
magic-state distillation factories feeding that rate,
which is where the physical-qubit count goes.

Exposure is the actionable part. Shor needs the public
key. Addresses that have never spent (P2PKH/P2WPKH
hashes) expose only a 160-bit hash: Grover gives a
quadratic speedup against a 160-bit preimage, i.e.
~2^80 quantum operations - still infeasible. Exposed
keys are the vulnerable set: P2PK outputs, any address
that has spent and been reused, and Taproot key-path
outputs (the output key is on-chain). The puzzle
multiples of five sit in this set by design; Puzzle 71
does not - its public key is unknown, which is exactly
why it must be scanned rather than Kangaroo'd, by
classical or quantum means alike.

All numbers here are model estimates with stated
assumptions, not measurements.
"""

# Roetteler et al. 2017, 256-bit ECC discrete log
LOGICAL_QUBITS = 2330
TOFFOLI_GATES = 126_000_000


def physical_qubits(logical=LOGICAL_QUBITS,
                    physical_per_logical=1000):
    return logical * physical_per_logical


def runtime_seconds(toffoli=TOFFOLI_GATES,
                    logical_cycle_us=1.0,
                    parallelism=1):
    """Gate-time floor: sequential Toffoli layers at the
    logical clock. Real machines are factory-bound."""
    return toffoli * logical_cycle_us * 1e-6 / parallelism


def grover_operations(hash_bits=160):
    return 2 ** (hash_bits // 2)


EXPOSURE = {
    "p2pk": "public key on-chain - Shor-vulnerable",
    "reused_address_after_spend":
        "public key revealed by the spend - Shor-vulnerable",
    "taproot_key_path":
        "output key on-chain - Shor-vulnerable",
    "fresh_p2pkh_p2wpkh":
        "160-bit hash only - Grover ~2^80, infeasible",
    "puzzle_multiple_of_5":
        "public key exposed by design - Shor-vulnerable",
    "puzzle_71":
        "public key unknown - hash-protected, scan-only",
}


def quantum_demo() -> dict:
    return {
        "logical_qubits": LOGICAL_QUBITS,
        "toffoli_gates": TOFFOLI_GATES,
        "physical_qubits_at_1000_to_1": physical_qubits(),
        "gate_time_floor_seconds_at_1us_cycle":
            round(runtime_seconds(), 1),
        "grover_ops_against_hash160": f"2^{80}",
        "exposed_categories": sum(
            1 for v in EXPOSURE.values()
            if "Shor-vulnerable" in v),
        "protected_categories": sum(
            1 for v in EXPOSURE.values()
            if "Shor-vulnerable" not in v),
    }
