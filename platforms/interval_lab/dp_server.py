"""Distinguished-point Kangaroo with a shared DP server.

The van Oorschot-Wiener architecture, for real: a tame-herd
worker process and a wild-herd worker process walk in
parallel and stream their distinguished points to a server
process over a queue. The server stores tame DPs and checks
every wild DP against them; on a collision it reconstructs
the key and shuts the herd down. This replaces Round 16's
single-process DP simulation and Round 18's partition pool
with the actual client-server shape production solvers use.
"""
import math
import multiprocessing as mp
import sys

from labcore import ROOT
from labcore.crypto import point_add, point_mul

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import make_lab_puzzle  # noqa: E402


def _jump_tables(width):
    n_jumps = 32
    mean_jump = max(1, math.isqrt(width) // 2)
    state = 1234567
    jumps = []
    for _ in range(n_jumps):
        state = (1103515245 * state + 12345) % (2 ** 31)
        jumps.append(1 + state % (2 * mean_jump))
    return jumps, [point_mul(j) for j in jumps]


def _herd(kind, start, start_dist, width, dp_bits, queue, stop):
    jumps, jump_points = _jump_tables(width)
    mask = (1 << dp_bits) - 1
    pos, dist = start, start_dist
    batch = []
    limit = 6 * width
    while dist - start_dist < limit and not stop.is_set():
        idx = pos[0] % 32
        pos = point_add(pos, jump_points[idx])
        dist += jumps[idx]
        if pos[0] & mask == 0:
            batch.append((pos, dist))
            if len(batch) >= 100:
                queue.put((kind, batch))
                batch = []
    if batch:
        queue.put((kind, batch))
    queue.put((kind, None))


def dp_server_search(bits: int = 20, dp_bits: int = 4) -> dict:
    secret, pub, lo, hi = make_lab_puzzle(bits)
    width = hi - lo
    queue = mp.Queue()
    stop = mp.Event()
    tame = mp.Process(target=_herd,
                      args=("tame", point_mul(hi), hi, width,
                            dp_bits, queue, stop))
    wild = mp.Process(target=_herd,
                      args=("wild", pub, 0, width,
                            dp_bits, queue, stop))
    tame.start()
    wild.start()
    table = {}
    found = None
    done = 0
    stored = 0
    while done < 2:
        kind, batch = queue.get()
        if batch is None:
            done += 1
            continue
        for pos, dist in batch:
            if kind == "tame":
                table[pos] = dist
                stored += 1
            elif pos in table:
                k = table[pos] - dist
                if lo <= k < hi and point_mul(k) == pub:
                    found = k
                    stop.set()
                    done = 2
                    break
        if found is not None:
            break
    for proc in (tame, wild):
        proc.join(timeout=5)
        if proc.is_alive():
            proc.terminate()
    return {"solved": found == secret, "dp_bits": dp_bits,
            "tame_points_stored": stored, "bits": bits}
