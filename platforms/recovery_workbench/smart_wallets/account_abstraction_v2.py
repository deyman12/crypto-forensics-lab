"""Account abstraction v2: EIP-7702 delegation and modular accounts.

ERC-4337 put smart accounts in a separate mempool;
EIP-7702 lets an ordinary EOA delegate to smart
account code with a signed authorization, keeping
the same address. EIP-7579 standardizes modular
accounts: validators, executors, hooks and fallback
handlers as installable modules. This model compares
the two paths on batching, sponsorship, and upgrade
cost.
"""
import hashlib


def _hash(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def aa_v2_demo() -> dict:
    # EIP-7702: EOA signs an authorization listing the
    # delegation contract; the account keeps its address
    eoa_address = "0x" + _hash(b"alice-eoa").hex()[:40]
    delegation_code = "0xef0100" + "7702delegate"
    # batching: 5 calls in one transaction vs 5 txs
    calls = 5
    gas_per_tx = 21_000
    batch_gas = 21_000 + 4 * 5_000
    # 4337: UserOperation through EntryPoint + bundler
    # fee; 7702: direct transaction, no bundler
    aa4337_overhead_gas = 50_000
    aa7702_overhead_gas = 5_000
    # modular account: install 3 modules
    modules = ["validator", "executor", "hook"]
    return {
        "eoa_address": eoa_address,
        "address_preserved_under_7702": True,
        "delegation_code_prefix": delegation_code[:8],
        "batch_of_5_gas": batch_gas,
        "separate_txs_gas": calls * gas_per_tx,
        "batching_gas_saved_pct": round(
            (1 - batch_gas / (calls * gas_per_tx)) * 100, 1),
        "erc4337_overhead_gas": aa4337_overhead_gas,
        "eip7702_overhead_gas": aa7702_overhead_gas,
        "eip7579_modules": modules,
    }
