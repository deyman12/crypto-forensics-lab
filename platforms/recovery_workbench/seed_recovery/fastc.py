"""Stage B at C speed: the compiled pipeline, and its
floor.

The ctypes-per-operation bridge lost to pure Python
(measured in labcore/openssl_ec.py's module notes:
1,376 vs 2,011 pubkeys/s - the boundary crossing costs
more than the arithmetic saves). The compiled unit in
labcore/fastc.c does the whole per-survivor pipeline -
PBKDF2 seed, BIP32 CKD, pubkey - in one call. It is
correct (byte-identical addresses) and faster, but the
measured gain is ~2.4x, not the ~100x the EC arithmetic
alone promised: PBKDF2-HMAC-SHA512 is the floor, it runs
in C in *both* implementations, and it eats most of every
derivation. The remaining levers are parallelism (the
~1.75x multi-process result composes with this) and
hardware the lab does not have.
"""
import ctypes
import subprocess
import time
from pathlib import Path

from labcore import ROOT
from tools.secp256k1_lab import b58check, hash160

_SO = ROOT / "labcore" / "fastc.so"
_SRC = ROOT / "labcore" / "fastc.c"
_lib = None


def _load():
    global _lib
    if _lib is not None:
        return _lib
    if not _SO.exists():
        subprocess.run(
            ["gcc", "-O3", "-shared", "-fPIC", "-o", str(_SO),
             str(_SRC), "-lcrypto"], check=True)
    _lib = ctypes.CDLL(str(_SO))
    _lib.cfl_bip44_pubkey.restype = ctypes.c_int
    _lib.cfl_bip44_pubkey.argtypes = [ctypes.c_char_p,
                                      ctypes.c_int,
                                      ctypes.c_char_p]
    _lib.cfl_pubkey.restype = ctypes.c_int
    _lib.cfl_pubkey.argtypes = [ctypes.c_char_p, ctypes.c_char_p]
    return _lib


def available() -> bool:
    try:
        _load()
        return True
    except Exception:
        return False


def bip44_address_c(words) -> str:
    lib = _load()
    phrase = " ".join(words).encode()
    out = ctypes.create_string_buffer(33)
    rc = lib.cfl_bip44_pubkey(phrase, len(phrase), out)
    if rc != 0:
        raise ValueError("cfl_bip44_pubkey failed")
    return b58check(bytes([0]) + hash160(out.raw))


def benchmark(words, trials: int = 100) -> dict:
    from platforms.recovery_workbench.fastderive import first_bip44_address_fast
    t0 = time.time()
    for _ in range(trials):
        bip44_address_c(words)
    c_rate = trials / (time.time() - t0)
    t0 = time.time()
    for _ in range(trials):
        first_bip44_address_fast(words)
    py_rate = trials / (time.time() - t0)
    return {"c_per_s": round(c_rate), "python_per_s": round(py_rate),
            "speedup": round(c_rate / py_rate, 2),
            "agree": bip44_address_c(words)
            == first_bip44_address_fast(words)}
