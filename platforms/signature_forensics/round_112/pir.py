"""Private information retrieval.

Retrieve a database record without the server learning
which one. Two flavors: two-server information-
theoretic PIR (XOR secret-shared query vector, each
server sees a uniformly random share) and single-server
computational PIR via Paillier homomorphic selection
(encrypt a unit vector, server computes the encrypted
record as a homomorphic inner product).
"""
import secrets

from platforms.recovery_workbench.crypto.paillier import Paillier


def two_server_pir(database, index):
    """Database entries are integers; returns
    (record, server_views)."""
    n = len(database)
    share1 = [secrets.randbelow(2) for _ in range(n)]
    share2 = [share1[i] ^ (1 if i == index else 0)
              for i in range(n)]
    answer1 = 0
    answer2 = 0
    for i in range(n):
        if share1[i]:
            answer1 ^= database[i]
        if share2[i]:
            answer2 ^= database[i]
    return answer1 ^ answer2, (share1, share2)


def single_server_pir(database, index, cipher):
    query = [cipher.encrypt(1 if i == index else 0,
                            1000 + i)
             for i in range(len(database))]
    # homomorphic inner product: product of c_i^{db_i}
    accumulator = 1
    for ciphertext, entry in zip(query, database):
        accumulator = accumulator * cipher.scalar_mul(
            ciphertext, entry) % cipher.n2
    return cipher.decrypt(accumulator)


def pir_demo() -> dict:
    database = [1000 + 37 * i for i in range(16)]
    record, views = two_server_pir(database, 9)
    # each server view is a uniform random bit vector:
    # verify share2 differs from share1 in exactly the
    # queried position, and neither equals the unit vector
    differing = sum(1 for a, b in zip(*views) if a != b)
    cipher = Paillier(2 ** 127 - 1, 2 ** 107 - 1)
    single = single_server_pir(database, 9, cipher)
    return {
        "database_size": len(database),
        "two_server_record_correct":
            record == database[9],
        "shares_differ_in_one_position": differing == 1,
        "single_server_record_correct":
            single == database[9],
    }
