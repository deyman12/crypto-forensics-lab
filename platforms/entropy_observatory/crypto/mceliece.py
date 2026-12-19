"""McEliece encryption: a hidden decodable code.

Public key is a scrambled generator matrix G' = SGP
(scrambler S, code generator G, permutation P);
encryption adds a deliberate error vector; only the
key holder can unscramble, decode away the errors, and
recover the message. An attacker faces decoding a
random linear code - NP-hard, and resistant to quantum
attacks since 1978. Classic McEliece is a NIST
post-quantum finalist whose price is enormous public
keys. Toy parameters here over Hamming(7,4).
"""
import random

from platforms.entropy_observatory.crypto.error_correcting_codes import G, decode


def _mat_mul(a: list, b: list) -> list:
    return [[sum(a[i][k] * b[k][j]
                 for k in range(len(b))) % 2
             for j in range(len(b[0]))]
            for i in range(len(a))]


def _vec_mul(vec: list, matrix: list) -> list:
    return [sum(vec[i] * matrix[i][j]
                for i in range(len(vec))) % 2
            for j in range(len(matrix[0]))]


def keygen(rng: random.Random):
    # scrambler S: invertible 4x4 (retry until det odd)
    while True:
        s = [[rng.randrange(2) for _ in range(4)]
             for _ in range(4)]
        # invertibility over GF(2) via elimination
        rows = [row[:] for row in s]
        rank = 0
        for col in range(4):
            pivot = next((r for r in range(rank, 4)
                          if rows[r][col]), None)
            if pivot is None:
                continue
            rows[rank], rows[pivot] = rows[pivot], rows[rank]
            for r in range(4):
                if r != rank and rows[r][col]:
                    rows[r] = [(x ^ y) for x, y in
                               zip(rows[r], rows[rank])]
            rank += 1
        if rank == 4:
            break
    permutation = list(range(7))
    rng.shuffle(permutation)
    p_matrix = [[1 if permutation[j] == i else 0
                 for j in range(7)] for i in range(7)]
    public = _mat_mul(_mat_mul(s, G), p_matrix)
    return (s, permutation), public


def encrypt(public: list, message: list,
            error_position: int) -> list:
    codeword = _vec_mul(message, public)
    codeword[error_position] ^= 1
    return codeword


def decrypt(private, ciphertext: list) -> list:
    s, permutation = private
    # undo permutation
    unpermuted = [0] * 7
    for j in range(7):
        unpermuted[permutation[j]] = ciphertext[j]
    # decode Hamming code: recovers message * S
    scrambled_message = decode(unpermuted)
    # invert S over GF(2)
    augmented = [s[i][:] + [1 if i == j else 0
                            for j in range(4)]
                 for i in range(4)]
    for col in range(4):
        pivot = next(r for r in range(col, 4)
                     if augmented[r][col])
        augmented[col], augmented[pivot] = \
            augmented[pivot], augmented[col]
        for r in range(4):
            if r != col and augmented[r][col]:
                augmented[r] = [(x ^ y) for x, y in
                                zip(augmented[r],
                                    augmented[col])]
    s_inv = [row[4:] for row in augmented]
    return _vec_mul(scrambled_message, s_inv)


def mceliece_demo() -> dict:
    rng = random.Random(7)
    private, public = keygen(rng)
    message = [1, 1, 0, 1]
    trials = 0
    correct = 0
    for error_position in range(7):
        ciphertext = encrypt(public, message,
                             error_position)
        trials += 1
        if decrypt(private, ciphertext) == message:
            correct += 1
    return {
        "trials": trials,
        "correct": correct,
        "all_error_positions_decrypt": correct == trials,
        "public_key_bits": 4 * 7,
    }
