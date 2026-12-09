"""OpenSSL EC bridge: secp256k1 arithmetic in C, via ctypes.

Everything else in the lab is pure Python - that was the
premise, and its costs are measured (a full BIP44
derivation ~9 ms, a Kangaroo step ~50 us of interpreter).
This module is the deliberate step outside the premise:
it binds the system libcrypto's EC functions through
ctypes (no compiled extension, no new dependency beyond
OpenSSL itself, which the OS already carries) and exposes
the two operations the hot loops need - scalar
multiplication of the generator, and point addition -
with points represented as compressed SEC bytes.

If libcrypto is unavailable, `available()` is False and
callers fall back to the pure-Python paths; the bridge is
an accelerator, never a requirement.
"""
import ctypes

_NID_SECP256K1 = 714  # OBJ_sn2nid("secp256k1")

_lib = None
_group = None
_ctx = None


def _load():
    global _lib, _group, _ctx
    if _lib is not None:
        return True
    try:
        lib = ctypes.CDLL("libcrypto.so.3")
    except OSError:
        try:
            lib = ctypes.CDLL("libcrypto.so")
        except OSError:
            return False
    vp = ctypes.c_void_p
    lib.EC_GROUP_new_by_curve_name.restype = vp
    lib.EC_GROUP_new_by_curve_name.argtypes = [ctypes.c_int]
    lib.EC_POINT_new.restype = vp
    lib.EC_POINT_new.argtypes = [vp]
    lib.BN_CTX_new.restype = vp
    lib.BN_new.restype = vp
    # every pointer crosses as c_void_p: without argtypes,
    # ctypes truncates Python ints to 32-bit C ints, which
    # segfaulted CI on all three Python versions (the local
    # heap happened to sit in low addresses - luck, not
    # correctness)
    lib.BN_bin2bn.restype = vp
    lib.BN_bin2bn.argtypes = [ctypes.c_char_p, ctypes.c_int, vp]
    lib.BN_num_bits.restype = ctypes.c_int
    lib.BN_num_bits.argtypes = [vp]
    lib.BN_bn2bin.restype = ctypes.c_int
    lib.BN_bn2bin.argtypes = [vp, ctypes.c_char_p]
    lib.EC_POINT_mul.restype = ctypes.c_int
    lib.EC_POINT_mul.argtypes = [vp, vp, vp, vp, vp, vp]
    lib.EC_POINT_add.restype = ctypes.c_int
    lib.EC_POINT_add.argtypes = [vp, vp, vp, vp, vp]
    lib.EC_POINT_get_affine_coordinates.restype = ctypes.c_int
    lib.EC_POINT_get_affine_coordinates.argtypes = [vp, vp, vp, vp, vp]
    lib.EC_POINT_set_affine_coordinates.restype = ctypes.c_int
    lib.EC_POINT_set_affine_coordinates.argtypes = [vp, vp, vp, vp, vp]
    lib.EC_POINT_free.argtypes = [vp]
    lib.BN_free.argtypes = [vp]
    group = lib.EC_GROUP_new_by_curve_name(_NID_SECP256K1)
    if not group:
        return False
    _lib, _group = lib, group
    _ctx = lib.BN_CTX_new()
    return True


def available() -> bool:
    return _load()


def _bn_from_int(v: int):
    lib = _lib
    bn = lib.BN_new()
    raw = v.to_bytes((v.bit_length() + 7) // 8 or 1, "big")
    lib.BN_bin2bn(raw, len(raw), bn)
    return bn


def _int_from_bn(bn) -> int:
    lib = _lib
    n = (lib.BN_num_bits(bn) + 7) // 8  # BN_num_bytes is a macro
    buf = ctypes.create_string_buffer(n)
    lib.BN_bn2bin(bn, buf)
    return int.from_bytes(buf.raw, "big")


def pubkey_point(priv: int):
    """priv * G as an (x, y) pair of ints, computed in C."""
    assert _load()
    lib = _lib
    pt = lib.EC_POINT_new(_group)
    k = _bn_from_int(priv)
    if not lib.EC_POINT_mul(_group, pt, k, None, None, _ctx):
        raise ValueError("EC_POINT_mul failed")
    x, y = lib.BN_new(), lib.BN_new()
    if not lib.EC_POINT_get_affine_coordinates(_group, pt, x, y, _ctx):
        raise ValueError("get_affine_coordinates failed")
    out = (_int_from_bn(x), _int_from_bn(y))
    lib.EC_POINT_free(pt)
    lib.BN_free(k); lib.BN_free(x); lib.BN_free(y)
    return out


def _point_from_xy(x: int, y: int):
    lib = _lib
    pt = lib.EC_POINT_new(_group)
    bx, by = _bn_from_int(x), _bn_from_int(y)
    if not lib.EC_POINT_set_affine_coordinates(_group, pt, bx, by, _ctx):
        raise ValueError("set_affine_coordinates failed")
    lib.BN_free(bx); lib.BN_free(by)
    return pt


def _xy_from_point(pt):
    lib = _lib
    x, y = lib.BN_new(), lib.BN_new()
    if not lib.EC_POINT_get_affine_coordinates(_group, pt, x, y, _ctx):
        raise ValueError("get_affine_coordinates failed")
    out = (_int_from_bn(x), _int_from_bn(y))
    lib.BN_free(x); lib.BN_free(y)
    return out


def point_add(p1, p2):
    """(x, y) point addition in C."""
    assert _load()
    lib = _lib
    a = _point_from_xy(*p1)
    b = _point_from_xy(*p2)
    r = lib.EC_POINT_new(_group)
    if not lib.EC_POINT_add(_group, r, a, b, _ctx):
        raise ValueError("EC_POINT_add failed")
    out = _xy_from_point(r)
    lib.EC_POINT_free(a); lib.EC_POINT_free(b); lib.EC_POINT_free(r)
    return out


def point_mul(k: int, pt):
    """k * pt, via the double-and-add ladder over point_add
    (the direct EC_POINT_mul form with a NULL generator
    coefficient fails on this libcrypto build; the ladder
    is ~log2(k) C additions and still far faster than the
    pure-Python path - and the lab's hot loops only need
    pubkey_point and point_add anyway)."""
    assert _load()
    result = None
    addend = pt
    while k:
        if k & 1:
            result = addend if result is None else point_add(result, addend)
        k >>= 1
        if k:
            addend = point_add(addend, addend)
    return result
