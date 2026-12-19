"""Error-correcting codes: redundancy that heals.

Hamming(7,4) encodes 4 data bits into 7 with 3 parity
bits; any single-bit error has a unique syndrome
pointing at the flipped position. Codes are the
substrate of code-based cryptography: McEliece hides a
decodable code inside a random-looking one, and
decoding a random linear code is NP-hard in general -
the gap the whole scheme lives in.
"""
# Hamming(7,4) generator, systematic form
G = [
    [1, 0, 0, 0, 1, 1, 0],
    [0, 1, 0, 0, 1, 0, 1],
    [0, 0, 1, 0, 0, 1, 1],
    [0, 0, 0, 1, 1, 1, 1],
]
# parity-check matrix
H = [
    [1, 1, 0, 1, 1, 0, 0],
    [1, 0, 1, 1, 0, 1, 0],
    [0, 1, 1, 1, 0, 0, 1],
]


def encode(message: list) -> list:
    return [sum(message[i] * G[i][j] for i in range(4)) % 2
            for j in range(7)]


def syndrome(codeword: list) -> tuple:
    return tuple(
        sum(H[i][j] * codeword[j] for j in range(7)) % 2
        for i in range(3))


def decode(received: list) -> list:
    syn = syndrome(received)
    corrected = list(received)
    if syn != (0, 0, 0):
        for position in range(7):
            trial = list(received)
            trial[position] ^= 1
            if syndrome(trial) == (0, 0, 0):
                corrected = trial
                break
    return corrected[:4]


def codes_demo() -> dict:
    message = [1, 0, 1, 1]
    codeword = encode(message)
    clean = decode(codeword)
    corrected_all = True
    for position in range(7):
        corrupted = list(codeword)
        corrupted[position] ^= 1
        if decode(corrupted) != message:
            corrected_all = False
    # two errors exceed the code's power
    double = list(codeword)
    double[0] ^= 1
    double[1] ^= 1
    double_result = decode(double)
    return {
        "codeword": "".join(map(str, codeword)),
        "clean_decode": clean == message,
        "all_single_errors_corrected": corrected_all,
        "double_error_uncorrectable":
            double_result != message,
        "rate": "4/7",
    }
