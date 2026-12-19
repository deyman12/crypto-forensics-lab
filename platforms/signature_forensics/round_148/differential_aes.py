"""Differential cryptanalysis of AES: the Square attack on 4 rounds.

AES is not broken in full, but its reduced-round
versions fall to structural attacks. The Square
attack (Daemen, Knudsen, Rijmen 1997) is an
integral attack: take 256 plaintexts that differ
only in one byte, so that byte ranges over all 256
values. After three rounds, the XOR of the 256
intermediate values in every byte position is
exactly zero - a property no random cipher has.
The attacker guesses one byte of the fourth-round
key, partially decrypts the 256 ciphertexts
through the last round, and keeps only the guess
whose XOR is zero. Wrong guesses survive with
probability 2^-8 per set, so two sets leave
essentially one candidate per byte. Sixteen bytes
times 256 guesses recovers the whole round key,
and the master key follows by inverting the key
schedule.

This is a real attack on a real cipher at reduced
rounds: 4-round AES falls in seconds, while
10-round AES needs 2^126 work and stands.
"""
import random

# Standard AES S-box and inverse.
SBOX = [
    0x63, 0x7c, 0x77, 0x7b, 0xf2, 0x6b, 0x6f, 0xc5,
    0x30, 0x01, 0x67, 0x2b, 0xfe, 0xd7, 0xab, 0x76,
    0xca, 0x82, 0xc9, 0x7d, 0xfa, 0x59, 0x47, 0xf0,
    0xad, 0xd4, 0xa2, 0xaf, 0x9c, 0xa4, 0x72, 0xc0,
    0xb7, 0xfd, 0x93, 0x26, 0x36, 0x3f, 0xf7, 0xcc,
    0x34, 0xa5, 0xe5, 0xf1, 0x71, 0xd8, 0x31, 0x15,
    0x04, 0xc7, 0x23, 0xc3, 0x18, 0x96, 0x05, 0x9a,
    0x07, 0x12, 0x80, 0xe2, 0xeb, 0x27, 0xb2, 0x75,
    0x09, 0x83, 0x2c, 0x1a, 0x1b, 0x6e, 0x5a, 0xa0,
    0x52, 0x3b, 0xd6, 0xb3, 0x29, 0xe3, 0x2f, 0x84,
    0x53, 0xd1, 0x00, 0xed, 0x20, 0xfc, 0xb1, 0x5b,
    0x6a, 0xcb, 0xbe, 0x39, 0x4a, 0x4c, 0x58, 0xcf,
    0xd0, 0xef, 0xaa, 0xfb, 0x43, 0x4d, 0x33, 0x85,
    0x45, 0xf9, 0x02, 0x7f, 0x50, 0x3c, 0x9f, 0xa8,
    0x51, 0xa3, 0x40, 0x8f, 0x92, 0x9d, 0x38, 0xf5,
    0xbc, 0xb6, 0xda, 0x21, 0x10, 0xff, 0xf3, 0xd2,
    0xcd, 0x0c, 0x13, 0xec, 0x5f, 0x97, 0x44, 0x17,
    0xc4, 0xa7, 0x7e, 0x3d, 0x64, 0x5d, 0x19, 0x73,
    0x60, 0x81, 0x4f, 0xdc, 0x22, 0x2a, 0x90, 0x88,
    0x46, 0xee, 0xb8, 0x14, 0xde, 0x5e, 0x0b, 0xdb,
    0xe0, 0x32, 0x3a, 0x0a, 0x49, 0x06, 0x24, 0x5c,
    0xc2, 0xd3, 0xac, 0x62, 0x91, 0x95, 0xe4, 0x79,
    0xe7, 0xc8, 0x37, 0x6d, 0x8d, 0xd5, 0x4e, 0xa9,
    0x6c, 0x56, 0xf4, 0xea, 0x65, 0x7a, 0xae, 0x08,
    0xba, 0x78, 0x25, 0x2e, 0x1c, 0xa6, 0xb4, 0xc6,
    0xe8, 0xdd, 0x74, 0x1f, 0x4b, 0xbd, 0x8b, 0x8a,
    0x70, 0x3e, 0xb5, 0x66, 0x48, 0x03, 0xf6, 0x0e,
    0x61, 0x35, 0x57, 0xb9, 0x86, 0xc1, 0x1d, 0x9e,
    0xe1, 0xf8, 0x98, 0x11, 0x69, 0xd9, 0x8e, 0x94,
    0x9b, 0x1e, 0x87, 0xe9, 0xce, 0x55, 0x28, 0xdf,
    0x8c, 0xa1, 0x89, 0x0d, 0xbf, 0xe6, 0x42, 0x68,
    0x41, 0x99, 0x2d, 0x0f, 0xb0, 0x54, 0xbb, 0x16,
]
INV_SBOX = [0] * 256
for _i, _v in enumerate(SBOX):
    INV_SBOX[_v] = _i

RCON = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80,
        0x1b, 0x36]

# State is a list of 16 bytes, column-major:
# state[4*col + row].


def _gmul(a, b):
    p = 0
    for _ in range(8):
        if b & 1:
            p ^= a
        hi = a & 0x80
        a = (a << 1) & 0xff
        if hi:
            a ^= 0x1b
        b >>= 1
    return p


def _sub_bytes(state):
    return [SBOX[b] for b in state]


def _inv_sub_bytes(state):
    return [INV_SBOX[b] for b in state]


def _shift_rows(state):
    out = [0] * 16
    for r in range(4):
        for c in range(4):
            out[4 * c + r] = state[4 * ((c + r) % 4) + r]
    return out


def _inv_shift_rows(state):
    out = [0] * 16
    for r in range(4):
        for c in range(4):
            out[4 * c + r] = state[4 * ((c - r) % 4) + r]
    return out


def _mix_columns(state):
    out = [0] * 16
    for c in range(4):
        s = state[4 * c:4 * c + 4]
        out[4 * c + 0] = (_gmul(s[0], 2) ^ _gmul(s[1], 3)
                          ^ s[2] ^ s[3])
        out[4 * c + 1] = (s[0] ^ _gmul(s[1], 2)
                          ^ _gmul(s[2], 3) ^ s[3])
        out[4 * c + 2] = (s[0] ^ s[1] ^ _gmul(s[2], 2)
                          ^ _gmul(s[3], 3))
        out[4 * c + 3] = (_gmul(s[0], 3) ^ s[1] ^ s[2]
                          ^ _gmul(s[3], 2))
    return out


def _add_round_key(state, rk):
    return [b ^ k for b, k in zip(state, rk)]


def expand_key(master, rounds=4):
    """Round keys 0..rounds for a reduced-round AES."""
    w = [list(master[i * 4:(i + 1) * 4]) for i in range(4)]
    for i in range(4, 4 * (rounds + 1)):
        temp = list(w[i - 1])
        if i % 4 == 0:
            temp = temp[1:] + temp[:1]
            temp = [SBOX[b] for b in temp]
            temp[0] ^= RCON[i // 4 - 1]
        w.append([a ^ b for a, b in zip(w[i - 4], temp)])
    return [sum(w[4 * r:4 * r + 4], []) for r in range(rounds + 1)]


def encrypt_block(plaintext, round_keys, rounds=4):
    state = _add_round_key(list(plaintext), round_keys[0])
    for r in range(1, rounds):
        state = _sub_bytes(state)
        state = _shift_rows(state)
        state = _mix_columns(state)
        state = _add_round_key(state, round_keys[r])
    state = _sub_bytes(state)
    state = _shift_rows(state)
    state = _add_round_key(state, round_keys[rounds])
    return state


def square_attack(master, rounds=4, sets=2, seed=0):
    """Recover the last round key with the Square attack.

    Returns (recovered_round_key, candidates_per_byte).
    """
    rng = random.Random(seed)
    round_keys = expand_key(master, rounds)
    # Sets of 256 plaintexts: byte 0 varies over all
    # values, the other 15 bytes are fixed per set.
    ciphertext_sets = []
    for _ in range(sets):
        base = [rng.randrange(256) for _ in range(16)]
        cts = []
        for v in range(256):
            pt = list(base)
            pt[0] = v
            cts.append(encrypt_block(pt, round_keys, rounds))
        ciphertext_sets.append(cts)
    # Partial decryption of the last round for one byte
    # position: ciphertext byte p is the round-4
    # SubBytes output of the state byte at position
    # q = 4*((col+row) % 4) + row, so undoing the final
    # AddRoundKey and SubBytes on ct[p] recovers that
    # state byte - whose XOR over the set is zero.
    recovered = [0] * 16
    candidates = []
    for p in range(16):
        good = []
        for guess in range(256):
            ok = True
            for cts in ciphertext_sets:
                x = 0
                for ct in cts:
                    x ^= INV_SBOX[ct[p] ^ guess]
                if x != 0:
                    ok = False
                    break
            if ok:
                good.append(guess)
        candidates.append(len(good))
        if len(good) != 1:
            return None, candidates
        recovered[p] = good[0]
    return recovered, candidates


def differential_aes_demo() -> dict:
    master = bytes(range(16))  # 00 01 ... 0f
    round_keys = expand_key(master, 4)
    recovered, candidates = square_attack(master, 4, sets=2)
    return {
        "rounds": 4,
        "chosen_plaintexts": 512,
        "round_key_recovered": recovered == round_keys[4],
        "candidates_per_byte": candidates,
        "full_aes_rounds": 10,
        "full_aes_status": "stands at 2^126 work",
    }
