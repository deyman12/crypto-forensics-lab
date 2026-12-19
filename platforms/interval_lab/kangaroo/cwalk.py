"""The Kangaroo walk in C: segments between distinguished
points - and why it barely helps.

A Kangaroo step is one point addition - the worst possible
shape for per-operation ctypes (measured: the bridge loses
to pure Python). The compiled cfl_walk instead runs whole
segments between distinguished points per call, Python
keeping the DP tables. The measured outcome is a second,
deeper negative result: raw walk throughput is 45,707
steps/s in C vs 40,501 in the lab's Python - a 1.13x
'win' that end-to-end noise eats. The reason is structural:
OpenSSL's generic EC point arithmetic is affine, so every
addition pays a field inversion, exactly like the lab's
affine path. Real Kangaroo speed (the RCKangaroo class of
tools) comes from Jacobian coordinates with batched
inversion in hand-written code - a from-scratch C engine,
not a library bridge. The bridge route is now measured
and closed; the lab's acceleration ledger reads: ctypes
per-op 0.7x, OpenSSL walk segments ~1.1x, compiled
full-pipeline derivation 2.2x (PBKDF2 floor),
multi-process 1.75-2.24x (composes with all of them).
"""
import ctypes
import random
import subprocess
import sys
import time

from labcore import ROOT
from labcore.crypto import G, point_mul
from tools.secp256k1_lab import pubkey_bytes

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import make_lab_puzzle  # noqa: E402

_SO = ROOT / "labcore" / "fastc.so"
_SRC = ROOT / "labcore" / "fastc.c"
_lib = None
JUMPS = 64


def _load():
    global _lib
    if _lib is not None:
        return _lib
    if not _SO.exists():
        subprocess.run(
            ["gcc", "-O3", "-shared", "-fPIC", "-o", str(_SO),
             str(_SRC), "-lcrypto"], check=True)
    lib = ctypes.CDLL(str(_SO))
    lib.cfl_walk.restype = ctypes.c_int
    lib.cfl_walk.argtypes = [
        ctypes.c_char_p, ctypes.c_char_p,
        ctypes.POINTER(ctypes.c_long), ctypes.c_int, ctypes.c_int,
        ctypes.c_long, ctypes.c_char_p,
        ctypes.POINTER(ctypes.c_long), ctypes.POINTER(ctypes.c_long)]
    _lib = lib
    return lib


def _point_bytes(pt) -> bytes:
    x, y = pt
    return bytes([2 | (y & 1)]) + x.to_bytes(32, "big")


def _decompress(b: bytes):
    from labcore.crypto import P
    x = int.from_bytes(b[1:], "big")
    y2 = (pow(x, 3, P) + 7) % P
    y = pow(y2, (P + 1) // 4, P)
    if (y & 1) != (b[0] & 1):
        y = P - y
    return (x, y)


def c_kangaroo(pub, lo, hi, dp_bits=4, seed=1):
    """Returns (key, total_steps, stored) using C walk
    segments and Python DP tables."""
    lib = _load()
    rng = random.Random(seed)
    width = hi - lo
    mean = max(2, int(width ** 0.5 / 8))
    jumps = [rng.randrange(1, 2 * mean) for _ in range(JUMPS)]
    jump_blob = b"".join(_point_bytes(point_mul(j)) for j in jumps)
    jump_dists = (ctypes.c_long * JUMPS)(*jumps)

    def segment(start_pt, max_steps):
        out = ctypes.create_string_buffer(33)
        dist = ctypes.c_long(0)
        steps = ctypes.c_long(0)
        rc = lib.cfl_walk(_point_bytes(start_pt), jump_blob,
                          jump_dists, JUMPS, dp_bits, max_steps,
                          out, ctypes.byref(dist),
                          ctypes.byref(steps))
        if rc != 0:
            raise ValueError("cfl_walk failed")
        return _decompress(out.raw), dist.value, steps.value

    tame = {}
    pt, dist = point_mul(lo), lo
    total = 0
    # tame: a step budget on the classic sqrt scale, storing
    # every DP the segments surface (an earlier version of
    # this solver filled a fixed 600-DP quota, which explodes
    # at high dp_bits - the budget, not the quota, is the
    # classic design)
    budget = int(3 * width ** 0.5) + 100
    tame_steps = 0
    while tame_steps < budget:
        pt, d, s = segment(pt, 200000)
        dist += d
        total += s
        tame_steps += s
        tame[_point_bytes(pt)] = dist
        if s == 0:
            break
    # wild: same budget, checking DPs against the table
    pt, dist = pub, 0
    wild_steps = 0
    while wild_steps < budget * 3:
        pt, d, s = segment(pt, 200000)
        dist -= d
        total += s
        wild_steps += s
        key_bytes = _point_bytes(pt)
        if key_bytes in tame:
            k = tame[key_bytes] + dist
            if lo <= k < hi and point_mul(k) == pub:
                return k, total, len(tame)
        if s == 0:
            break
    return None, total, len(tame)


def cwalk_demo(bits: int = 22, dp_bits: int = 8) -> dict:
    from platforms.interval_lab.kangaroo.dp_kangaroo import dp_kangaroo
    secret, pub, lo, hi = make_lab_puzzle(bits, 0.37)
    t0 = time.time()
    key, steps_c, stored_c = c_kangaroo(pub, lo, hi, dp_bits=dp_bits)
    dt_c = time.time() - t0
    t0 = time.time()
    key2, steps_py, stored_py = dp_kangaroo(pub, lo, hi,
                                            dp_bits=dp_bits, seed=1)
    dt_py = time.time() - t0
    return {"solved_c": key == secret, "seconds_c": round(dt_c, 2),
            "steps_c": steps_c,
            "solved_py": key2 == secret,
            "seconds_py": round(dt_py, 2), "steps_py": steps_py}
