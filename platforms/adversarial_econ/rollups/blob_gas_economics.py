"""Blob gas economics: what rollups pay for data.

Blobs replaced calldata as the cheap data layer:
one blob (128 KiB) costs one blob-gas unit per byte
at a separate base fee, while calldata costs 16 gas
per byte on the execution market. A rollup posting
10,000 transactions per blob pays a fraction of a
cent per transaction in data costs; the fee market
adjusts so demand tracks the 3-blob target.
"""
import math

BLOB_SIZE_BYTES = 131072
CALLDATA_GAS_PER_BYTE = 16
BLOB_GAS_PER_BLOB = 131072


def blob_gas_economics_demo() -> dict:
    eth_price = 3000
    gas_price_gwei = 20
    blob_fee_gwei = 1
    # cost of one blob via calldata vs blob market
    calldata_cost_eth = BLOB_SIZE_BYTES * \
        CALLDATA_GAS_PER_BYTE * gas_price_gwei * 1e-9
    blob_cost_eth = BLOB_GAS_PER_BLOB * blob_fee_gwei * 1e-9
    tx_per_blob = 10_000
    return {
        "blob_size_bytes": BLOB_SIZE_BYTES,
        "calldata_cost_per_blob_usd": round(
            calldata_cost_eth * eth_price, 2),
        "blob_cost_per_blob_usd": round(
            blob_cost_eth * eth_price, 4),
        "cost_ratio_calldata_vs_blob": round(
            calldata_cost_eth / blob_cost_eth, 1),
        "data_cost_per_tx_usd": round(
            blob_cost_eth * eth_price / tx_per_blob, 5),
        "tx_per_blob": tx_per_blob,
        "blob_fee_gwei": blob_fee_gwei,
    }
