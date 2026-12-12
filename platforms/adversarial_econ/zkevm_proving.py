"""zkEVM proving: circuit types, proving time, and prover economics.

zkEVMs prove EVM execution in zero knowledge. Type 1
is fully Ethereum-equivalent (slowest to prove),
Type 2 is EVM-equivalent with small changes, Type 3
drops some opcodes, Type 4 compiles to a custom VM
(fastest). Proving time scales with gas and circuit
size; recursion compresses many proofs into one.
This model compares proving time and cost across
types for a typical block.
"""
import math


def zkevm_proving_demo() -> dict:
    # proving time per million gas, in seconds, by type
    proving_seconds_per_mgas = {
        "type_1_ethereum_equivalent": 120,
        "type_2_evm_equivalent": 60,
        "type_3_almost_evm": 30,
        "type_4_custom_vm": 10,
    }
    block_gas_millions = 15
    results = {}
    for name, seconds in proving_seconds_per_mgas.items():
        proving_time = seconds * block_gas_millions
        # prover cost: $0.05 per proving-second on GPU
        cost = proving_time * 0.05
        results[name] = {
            "proving_time_seconds": proving_time,
            "prover_cost_usd": round(cost, 2),
        }
    # recursion: 100 block proofs into one, ~10x overhead
    # on the final proof but one L1 verification
    recursion_overhead = 1.1
    return {
        "block_gas_millions": block_gas_millions,
        "proving_by_type": results,
        "fastest_vs_slowest": round(
            results["type_1_ethereum_equivalent"][
                "proving_time_seconds"] /
            results["type_4_custom_vm"][
                "proving_time_seconds"], 1),
        "recursion_overhead": recursion_overhead,
        "l1_verification_gas": 300_000,
    }
