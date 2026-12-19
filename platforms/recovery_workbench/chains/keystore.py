"""Web3 Secret Storage (Ethereum keystore JSON):
password-encrypted private keys, decrypted from spec.

The classic Ethereum wallet file: the private key is
encrypted with AES-128-CTR under a key derived from the
password by scrypt (or PBKDF2), and authenticated by a
Keccak-256 MAC over the ciphertext. Forgetting the
password is the recovery case; the MAC is what makes
password guessing verifiable offline, at scrypt's cost
per guess.

AES-128 is implemented here from FIPS-197 (encryption
direction only - CTR mode needs nothing else), verified
against the FIPS-197 test vector. Decryption checks the
MAC before returning anything: a wrong password fails
loudly instead of producing a plausible wrong key.
"""
import hashlib
import json
import os

from platforms.recovery_workbench.multichain import keccak256

# ---------------- AES-128 (FIPS-197, encrypt only) ----------------

def _gf_mul(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        a = ((a << 1) ^ (0x1B if a & 0x80 else 0)) & 0xFF
        b >>= 1
    return result


def _build_sbox():
    sbox = []
    for i in range(256):
        inv = 0
        if i:
            # multiplicative inverse via exponentiation
            inv = 1
            base, exp = i, 254
            while exp:
                if exp & 1:
                    inv = _gf_mul(inv, base)
                base = _gf_mul(base, base)
                exp >>= 1
        s = inv
        for shift in (1, 2, 3, 4):
            s ^= ((inv << shift) | (inv >> (8 - shift))) & 0xFF
        sbox.append((s ^ 0x63) & 0xFF)
    return sbox


_SBOX = _build_sbox()
_RCON = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80,
         0x1B, 0x36]


def _key_expansion(key: bytes):
    words = [list(key[i:i + 4]) for i in range(0, 16, 4)]
    for i in range(4, 44):
        temp = list(words[i - 1])
        if i % 4 == 0:
            temp = temp[1:] + temp[:1]
            temp = [_SBOX[b] for b in temp]
            temp[0] ^= _RCON[i // 4 - 1]
        words.append([words[i - 4][j] ^ temp[j]
                      for j in range(4)])
    return words


def aes128_encrypt_block(key: bytes, block: bytes) -> bytes:
    words = _key_expansion(key)
    state = [[block[r + 4 * c] for c in range(4)]
             for r in range(4)]

    def add_round_key(round_no):
        for c in range(4):
            for r in range(4):
                state[r][c] ^= words[round_no * 4 + c][r]

    def sub_bytes():
        for r in range(4):
            for c in range(4):
                state[r][c] = _SBOX[state[r][c]]

    def shift_rows():
        for r in range(1, 4):
            state[r] = state[r][r:] + state[r][:r]

    def mix_columns():
        for c in range(4):
            col = [state[r][c] for r in range(4)]
            state[0][c] = _gf_mul(col[0], 2) ^ _gf_mul(col[1], 3) \
                ^ col[2] ^ col[3]
            state[1][c] = col[0] ^ _gf_mul(col[1], 2) \
                ^ _gf_mul(col[2], 3) ^ col[3]
            state[2][c] = col[0] ^ col[1] \
                ^ _gf_mul(col[2], 2) ^ _gf_mul(col[3], 3)
            state[3][c] = _gf_mul(col[0], 3) ^ col[1] \
                ^ col[2] ^ _gf_mul(col[3], 2)

    add_round_key(0)
    for round_no in range(1, 10):
        sub_bytes()
        shift_rows()
        mix_columns()
        add_round_key(round_no)
    sub_bytes()
    shift_rows()
    add_round_key(10)
    return bytes(state[r][c] for c in range(4)
                 for r in range(4))


def _aes_ctr_crypt(key: bytes, iv: bytes, data: bytes) -> bytes:
    out = bytearray()
    counter = int.from_bytes(iv, "big")
    for off in range(0, len(data), 16):
        keystream = aes128_encrypt_block(
            key, counter.to_bytes(16, "big"))
        chunk = data[off:off + 16]
        out.extend(a ^ b for a, b in zip(chunk, keystream))
        counter += 1
    return bytes(out)


# ---------------- keystore ----------------

def _derive_key(password: bytes, kdf: str, params: dict) -> bytes:
    salt = bytes.fromhex(params["salt"])
    if kdf == "scrypt":
        return hashlib.scrypt(
            password, salt=salt, n=params["n"],
            r=params["r"], p=params["p"], dklen=params["dklen"],
            maxmem=1024 * 1024 * 1024)
    if kdf == "pbkdf2":
        if params.get("prf", "hmac-sha256") != "hmac-sha256":
            raise ValueError("unsupported pbkdf2 prf")
        return hashlib.pbkdf2_hmac(
            "sha256", password, salt, params["c"],
            dklen=params["dklen"])
    raise ValueError(f"unsupported kdf: {kdf}")


def decrypt_keystore(keystore: dict, password: str) -> bytes:
    """Returns the 32-byte private key. Raises ValueError
    on a wrong password (MAC mismatch)."""
    crypto = keystore["crypto"]
    if crypto["cipher"] != "aes-128-ctr":
        raise ValueError(f"unsupported cipher: {crypto['cipher']}")
    derived = _derive_key(password.encode(), crypto["kdf"],
                          crypto["kdfparams"])
    ciphertext = bytes.fromhex(crypto["ciphertext"])
    mac = keccak256(derived[16:32] + ciphertext).hex()
    if mac != crypto["mac"].lower():
        raise ValueError("MAC mismatch: wrong password")
    iv = bytes.fromhex(crypto["cipherparams"]["iv"])
    return _aes_ctr_crypt(derived[:16], iv, ciphertext)


def encrypt_keystore(private_key: bytes, password: str,
                     kdf: str = "scrypt") -> dict:
    """Create a keystore (for round-trip verification and
    owner backups)."""
    salt = os.urandom(32)
    iv = os.urandom(16)
    if kdf == "scrypt":
        params = {"dklen": 32, "n": 262144, "r": 8, "p": 1,
                  "salt": salt.hex()}
    else:
        params = {"dklen": 32, "c": 262144, "prf": "hmac-sha256",
                  "salt": salt.hex()}
    derived = _derive_key(password.encode(), kdf, params)
    ciphertext = _aes_ctr_crypt(derived[:16], iv, private_key)
    mac = keccak256(derived[16:32] + ciphertext).hex()
    return {
        "version": 3,
        "crypto": {
            "cipher": "aes-128-ctr",
            "cipherparams": {"iv": iv.hex()},
            "ciphertext": ciphertext.hex(),
            "kdf": kdf,
            "kdfparams": params,
            "mac": mac,
        },
    }


def keystore_demo() -> dict:
    # FIPS-197 Appendix B vector
    aes_ok = aes128_encrypt_block(
        bytes.fromhex("000102030405060708090a0b0c0d0e0f"),
        bytes.fromhex("00112233445566778899aabbccddeeff"),
    ).hex() == "69c4e0d86a7b0430d8cdb78070b4c55a"
    private_key = bytes.fromhex(
        "7a28b5ba57c53603b0b07b56bba752f7784f95447a28b5ba"
        "57c53603b0b07b56")
    results = {"aes_fips197_vector": aes_ok}
    for kdf in ("scrypt", "pbkdf2"):
        ks = encrypt_keystore(private_key, "testpassword", kdf)
        recovered = decrypt_keystore(ks, "testpassword")
        try:
            decrypt_keystore(ks, "wrongpassword")
            wrong_rejected = False
        except ValueError:
            wrong_rejected = True
        results[kdf] = {
            "roundtrip": recovered == private_key,
            "wrong_password_rejected": wrong_rejected,
        }
    return results
