"""Full danksharding: 64 blobs per block with DAS.

Full danksharding scales blobs from 6 to 64 per
block (8 MiB per block, about 0.7 MB/s) while keeping
per-node bandwidth bounded through PeerDAS custody
and sampling. The binding constraints are not
throughput but node bandwidth, custody redundancy,
and the time to reconstruct a missing blob before
the next block.
"""
import math

BLOB_SIZE_KIB = 128
FULL_BLOBS = 64
SLOT_SECONDS = 12


def full_danksharding_demo() -> dict:
    block_bytes = FULL_BLOBS * BLOB_SIZE_KIB * 1024
    throughput_mb_s = block_bytes / SLOT_SECONDS / 1e6
    # per-node: custody 8/512 columns of each blob
    # plus sampling; bandwidth in KiB per slot
    custody_fraction = 8 / 512
    custody_kib = FULL_BLOBS * BLOB_SIZE_KIB * \
        custody_fraction
    sampling_kib = 8 * 0.5
    node_kib_per_slot = custody_kib + sampling_kib
    # reconstruction time: fetching 256 columns at
    # 1 MB/s per peer
    reconstruction_seconds = 256 * 0.5 / 1000
    # rollup capacity: ~5000 tx per blob (compressed)
    tx_per_blob = 5000
    tps = FULL_BLOBS * tx_per_blob / SLOT_SECONDS
    return {
        "blobs_per_block": FULL_BLOBS,
        "block_size_mb": round(block_bytes / 1e6, 2),
        "throughput_mb_per_second": round(
            throughput_mb_s, 2),
        "node_bandwidth_kib_per_slot": round(
            node_kib_per_slot, 1),
        "reconstruction_seconds": round(
            reconstruction_seconds, 2),
        "estimated_rollup_tps": int(tps),
    }
