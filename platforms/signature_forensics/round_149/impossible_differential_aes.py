"""Impossible differential cryptanalysis of AES
(Biham-Keller 2000) and a complete key recovery on
Mini-AES.

An impossible differential is a difference pattern
with probability exactly zero, proved by a
miss-in-the-middle: a forward trail and a backward
trail that contradict each other in the middle round.
Biham and Keller's 4-round AES differential says a
pair differing in one byte can never produce a
ciphertext difference that is zero on a whole diagonal
(1,6,11,16), (2,7,12,13), (3,8,9,14) or (4,5,10,15)
in 1-based byte numbering. The subspace-trail form
(Grosso et al., ToSC) is the same fact: with rounds
counted including MixColumns, the output can never lie
in a mixed space M_J with |J| = 3, because that would
force a whole column of the state before the last
MixColumns to be zero while the forward trail makes
that state fully active.

Both statements are verified here, and the key
recovery is demonstrated end to end on Mini-AES
(Phan's 16-bit teaching cipher, 2x2 nibble state),
where everything is small enough to check
exhaustively: the 2-round truncated differential
confines the output difference to an 8-dimensional
mixed space, and guessing the 16-bit last-round key
in two independent 8-bit halves filters every wrong
guess, because a wrong guess takes the difference
outside that space. Full 5-round AES key recovery
needs about 2^32 chosen plaintexts for the same
reason (a 32-bit diagonal condition against 2^32
key guesses), so it is demonstrated, not executed.
"""
import random

from platforms.signature_forensics.round_148.differential_aes import (_inv_shift_rows, _mix_columns,
                               _shift_rows, encrypt_block,
                               expand_key)

# ------------------------------------------------------------ real AES

DIAGONALS = [(0, 5, 10, 15), (1, 6, 11, 12),
             (2, 7, 8, 13), (3, 4, 9, 14)]


def _shift_rows_mask(mask):
    """Active-byte mask through ShiftRows: byte (r,c) moves
    to (r, (c-r) % 4)."""
    out = 0
    for r in range(4):
        for c in range(4):
            if mask & (1 << (4 * c + r)):
                out |= 1 << (4 * ((c - r) % 4) + r)
    return out


def _mix_columns_mask(mask):
    """Active-byte mask through MixColumns (MDS, branch
    number 5): a column with any active byte becomes a
    fully active column; an all-zero column stays zero."""
    out = 0
    for c in range(4):
        col = (mask >> (4 * c)) & 0xF
        if col:
            out |= 0xF << (4 * c)
    return out


def _forward_trail():
    """Support of the difference, starting from one byte
    (byte 0), through two rounds."""
    m = 1 << 0
    steps = [m]
    for _ in range(2):
        m = _mix_columns_mask(_shift_rows_mask(m))
        steps.append(m)
    return steps


def _mds_check():
    """MixColumns maps any single-byte difference in a
    column to a fully active column (exhaustive over all
    255 nonzero values and all 4 positions)."""
    for pos in range(4):
        for v in range(1, 256):
            state = [0] * 16
            state[pos] = v
            out = _mix_columns(state)
            if any(b == 0 for b in out[:4]):
                return False
    return True


def _encrypt_full_mc(plaintext, round_keys, rounds=4):
    """4-round AES with MixColumns in every round,
    including the last (the ToSC round counting)."""
    from platforms.signature_forensics.round_148.differential_aes import (_add_round_key,
                                   _sub_bytes)
    state = _add_round_key(list(plaintext), round_keys[0])
    for r in range(1, rounds + 1):
        state = _sub_bytes(state)
        state = _shift_rows(state)
        state = _mix_columns(state)
        state = _add_round_key(state, round_keys[r])
    return state


def _inv_mix_columns(state):
    """Inverse MixColumns (matrix [[14,11,13,9],
    [9,14,11,13],[13,9,14,11],[11,13,9,14]])."""
    from platforms.signature_forensics.round_148.differential_aes import _gmul
    out = [0] * 16
    for c in range(4):
        s = state[4 * c:4 * c + 4]
        out[4 * c + 0] = (_gmul(s[0], 14) ^ _gmul(s[1], 11)
                          ^ _gmul(s[2], 13) ^ _gmul(s[3], 9))
        out[4 * c + 1] = (_gmul(s[0], 9) ^ _gmul(s[1], 14)
                          ^ _gmul(s[2], 11) ^ _gmul(s[3], 13))
        out[4 * c + 2] = (_gmul(s[0], 13) ^ _gmul(s[1], 9)
                          ^ _gmul(s[2], 14) ^ _gmul(s[3], 11))
        out[4 * c + 3] = (_gmul(s[0], 11) ^ _gmul(s[1], 13)
                          ^ _gmul(s[2], 9) ^ _gmul(s[3], 14))
    return out


def _in_mixed_space(diff, zero_col=3):
    """True iff InvMixColumns(diff) has the given column
    all zero, i.e. diff lies in M_J with J the other
    three columns."""
    pre = _inv_mix_columns(list(diff))
    return all(b == 0 for b in pre[4 * zero_col:4 * zero_col + 4])


def real_aes_checks():
    rng = random.Random(149)
    master = [rng.randrange(256) for _ in range(16)]
    rks = expand_key(master, 4)
    trail = _forward_trail()
    mds = _mds_check()
    diag_violations = 0
    mixed_violations = 0
    pairs = 2000
    for _ in range(pairs):
        base = [rng.randrange(256) for _ in range(16)]
        p2 = list(base)
        p2[0] ^= rng.randrange(1, 256)
        c1 = encrypt_block(base, rks, 4)
        c2 = encrypt_block(p2, rks, 4)
        d = [a ^ b for a, b in zip(c1, c2)]
        for diag in DIAGONALS:
            if all(d[i] == 0 for i in diag):
                diag_violations += 1
        f1 = _encrypt_full_mc(base, rks, 4)
        f2 = _encrypt_full_mc(p2, rks, 4)
        fd = [a ^ b for a, b in zip(f1, f2)]
        if _in_mixed_space(fd):
            mixed_violations += 1
    return {"forward_trail_masks": trail,
            "forward_trail_all_active_after_2_rounds":
                trail[-1] == 0xFFFF,
            "mixcolumns_mds_spreads_single_byte": mds,
            "pairs_tested": pairs,
            "diagonal_zero_violations": diag_violations,
            "mixed_space_violations": mixed_violations}


# ------------------------------------------------------------ Mini-AES

SBOX4 = [0xE, 0x4, 0xD, 0x1, 0x2, 0xF, 0xB, 0x8,
         0x3, 0xA, 0x6, 0xC, 0x5, 0x9, 0x0, 0x7]
INV_SBOX4 = [0] * 16
for _i, _v in enumerate(SBOX4):
    INV_SBOX4[_v] = _i


def _gf4_mul(a, b):
    p = 0
    for _ in range(4):
        if b & 1:
            p ^= a
        b >>= 1
        a = ((a << 1) ^ (0x13 if a & 8 else 0)) & 0xF
    return p


def _sub_nib(state):
    return [SBOX4[x] for x in state]


def _inv_sub_nib(state):
    return [INV_SBOX4[x] for x in state]


def _shift_rows4(state):
    """Row 1 swaps: (a, b, c, d) -> (a, d, c, b)."""
    a, b, c, d = state
    return [a, d, c, b]


def _inv_shift_rows4(state):
    return _shift_rows4(state)


def _mix_columns4(state):
    a, b, c, d = state
    return [a ^ _gf4_mul(b, 2), _gf4_mul(a, 2) ^ b,
            c ^ _gf4_mul(d, 2), _gf4_mul(c, 2) ^ d]


def _inv_mix_columns4(state):
    """Inverse of [[1,2],[2,1]] over GF(2^4): the matrix
    squares to 5*I, and 5^{-1} = 11, so the inverse is
    11 * [[1,2],[2,1]] = [[11,5],[5,11]] per column."""
    a, b, c, d = state
    return [_gf4_mul(a, 11) ^ _gf4_mul(b, 5),
            _gf4_mul(a, 5) ^ _gf4_mul(b, 11),
            _gf4_mul(c, 11) ^ _gf4_mul(d, 5),
            _gf4_mul(c, 5) ^ _gf4_mul(d, 11)]


def _mini_key_schedule(master):
    """Teaching key schedule (Phan-style): w[i] =
    w[i-2] ^ SubNib(RotNib(w[i-1])) ^ Rcon, Rcon =
    0x01, 0x02, 0x04. Returns round keys k0..k3 as
    4-nibble lists."""
    w = [master[0], master[1]]
    for i, rcon in ((2, 0x01), (4, 0x02), (6, 0x04)):
        prev = w[i - 1]
        rot = ((prev & 0xF) << 4) | (prev >> 4)
        sub = (SBOX4[rot >> 4] << 4) | SBOX4[rot & 0xF]
        w.append(w[i - 2] ^ sub ^ rcon)
        w.append(w[i] ^ w[i - 1])
    keys = []
    for r in range(4):
        keys.append([w[2 * r] >> 4, w[2 * r] & 0xF,
                     w[2 * r + 1] >> 4, w[2 * r + 1] & 0xF])
    return keys


def mini_encrypt(pt, keys, rounds=3):
    state = [a ^ b for a, b in zip(pt, keys[0])]
    for r in range(1, rounds):
        state = _sub_nib(state)
        state = _shift_rows4(state)
        state = _mix_columns4(state)
        state = [a ^ b for a, b in zip(state, keys[r])]
    state = _sub_nib(state)
    state = _shift_rows4(state)
    state = [a ^ b for a, b in zip(state, keys[rounds])]
    return state


def mini_encrypt_mc(pt, keys, rounds):
    """Mini-AES with MixColumns in every round (the
    differential's round counting): returns the state
    after `rounds` full rounds."""
    state = [a ^ b for a, b in zip(pt, keys[0])]
    for r in range(1, rounds + 1):
        state = _sub_nib(state)
        state = _shift_rows4(state)
        state = _mix_columns4(state)
        state = [a ^ b for a, b in zip(state, keys[r])]
    return state


def _mini_differential_check():
    """Exhaustive: every pair with a single-nibble input
    difference, 2 full rounds (MixColumns in both). The
    output difference must always satisfy d[1] = 2*d[0]
    and d[2] = 2*d[3] (the mixed space M_diag)."""
    keys = _mini_key_schedule([0x2B, 0x7E])
    bad = 0
    for pt0 in range(16):
        for rest in range(4096):
            base = [pt0, (rest >> 8) & 0xF,
                    (rest >> 4) & 0xF, rest & 0xF]
            for delta in range(1, 16):
                p2 = list(base)
                p2[0] ^= delta
                c1 = mini_encrypt_mc(base, keys, 2)
                c2 = mini_encrypt_mc(p2, keys, 2)
                d = [a ^ b for a, b in zip(c1, c2)]
                if d[1] != _gf4_mul(d[0], 2) or \
                        d[2] != _gf4_mul(d[3], 2):
                    bad += 1
    return bad


def _mini_key_recovery():
    """3-round Mini-AES, 2-round differential, guess the
    16-bit last-round key in two independent 8-bit
    halves. A guess is wrong when any pair takes the
    partially decrypted difference outside M_diag."""
    rng = random.Random(149)
    master = [rng.randrange(256), rng.randrange(256)]
    keys = _mini_key_schedule(master)
    true_k3 = keys[3]
    # pairs with a single-nibble input difference
    pairs = []
    for _ in range(200):
        base = [rng.randrange(16) for _ in range(4)]
        p2 = list(base)
        p2[0] ^= rng.randrange(1, 16)
        pairs.append((mini_encrypt(base, keys, 3),
                      mini_encrypt(p2, keys, 3)))

    def partial(ct, k3):
        s = [a ^ b for a, b in zip(ct, k3)]
        s = _inv_shift_rows4(s)
        return _inv_sub_nib(s)

    # half A: key nibbles 0 and 3, condition
    # d[1] = 2*d[0]; half B: nibbles 1 and 2,
    # condition d[2] = 2*d[3].
    def survivors(half):
        out = []
        for g0 in range(16):
            for g1 in range(16):
                k3 = [0, 0, 0, 0]
                if half == "A":
                    k3[0], k3[3] = g0, g1
                else:
                    k3[1], k3[2] = g0, g1
                ok = True
                for c1, c2 in pairs:
                    s1 = partial(c1, k3)
                    s2 = partial(c2, k3)
                    d = [a ^ b for a, b in zip(s1, s2)]
                    if half == "A":
                        if d[1] != _gf4_mul(d[0], 2):
                            ok = False
                            break
                    else:
                        if d[2] != _gf4_mul(d[3], 2):
                            ok = False
                            break
                if ok:
                    out.append((g0, g1))
        return out

    surv_a = survivors("A")
    surv_b = survivors("B")
    rec = [surv_a[0][0] if len(surv_a) == 1 else None,
           surv_b[0][0] if len(surv_b) == 1 else None,
           surv_b[0][1] if len(surv_b) == 1 else None,
           surv_a[0][1] if len(surv_a) == 1 else None]
    return {"true_last_round_key": true_k3,
            "recovered_last_round_key": rec,
            "key_recovered": rec == true_k3,
            "survivors_half_a": len(surv_a),
            "survivors_half_b": len(surv_b),
            "pairs_used": len(pairs)}


def impossible_differential_demo() -> dict:
    real = real_aes_checks()
    diff_bad = _mini_differential_check()
    rec = _mini_key_recovery()
    return {"real_aes": real,
            "mini_aes": {
                "exhaustive_2round_pairs": 16 * 4096 * 15,
                "mixed_space_violations": diff_bad,
                "key_recovery": rec,
            },
            "full_aes_5round_data_estimate":
                "about 2^32 chosen plaintexts (32-bit "
                "diagonal condition against 2^32 key "
                "guesses); demonstrated on Mini-AES, not "
                "executed on AES"}
