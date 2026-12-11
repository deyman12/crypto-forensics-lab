"""zkVMs: prove arbitrary programs by tracing execution.

A RISC-V zkVM records every instruction cycle into a
trace and proves the trace satisfies the CPU
constraints. Developers write normal Rust; the proof
covers execution correctness. Cost scales with cycle
count, so proving an Ethereum block (hundreds of
millions of cycles) is the benchmark that matters.
"""


def proving_seconds(cycles: int,
                    cycles_per_second: int = 10_000_000):
    return cycles / cycles_per_second


def zkvm_demo() -> dict:
    simple_program = 1_000_000
    eth_block = 300_000_000
    return {
        "simple_program_seconds": proving_seconds(
            simple_program),
        "eth_block_seconds_single_gpu": proving_seconds(
            eth_block),
        "eth_block_seconds_10_gpus": proving_seconds(
            eth_block) / 10,
        "slot_seconds": 12,
    }
