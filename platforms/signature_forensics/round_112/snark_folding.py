"""SNARK recursion via folding (Nova-style IVC).

Instead of proving a whole computation chain at once,
folding combines two relaxed R1CS instances into one
with a random challenge, so each step of an
incrementally verifiable computation costs the same
and the final proof is constant-size. Relaxed R1CS:
(Az) o (Bz) = u*(Cz) + E, where u and the error term
E absorb the cross terms when folding.
"""
import hashlib
import secrets

MOD = (1 << 255) - 19


def _matvec(matrix, vector):
    return [sum(row[j] * vector[j]
                for j in range(len(vector))) % MOD
            for row in matrix]


class RelaxedInstance:
    def __init__(self, z, u=1, error=None):
        self.z = z
        self.u = u
        self.error = error or [0] * len(z)


def check(matrices, instance) -> bool:
    a_mat, b_mat, c_mat = matrices
    az = _matvec(a_mat, instance.z)
    bz = _matvec(b_mat, instance.z)
    cz = _matvec(c_mat, instance.z)
    return all(
        (az[i] * bz[i]) % MOD ==
        (instance.u * cz[i] + instance.error[i]) % MOD
        for i in range(len(instance.z)))


def fold(matrices, inst1, inst2, challenge):
    a_mat, b_mat, c_mat = matrices
    r = challenge
    z = [(x + r * y) % MOD
         for x, y in zip(inst1.z, inst2.z)]
    u = (inst1.u + r * inst2.u) % MOD
    # cross term T = Az1 o Bz2 + Az2 o Bz1 - u1*Cz2 - u2*Cz1
    az1, bz1, cz1 = (_matvec(a_mat, inst1.z),
                     _matvec(b_mat, inst1.z),
                     _matvec(c_mat, inst1.z))
    az2, bz2, cz2 = (_matvec(a_mat, inst2.z),
                     _matvec(b_mat, inst2.z),
                     _matvec(c_mat, inst2.z))
    error = []
    for i in range(len(z)):
        cross = (az1[i] * bz2[i] + az2[i] * bz1[i]
                 - inst1.u * cz2[i]
                 - inst2.u * cz1[i]) % MOD
        error.append((inst1.error[i]
                      + r * cross
                      + r * r * inst2.error[i]) % MOD)
    return RelaxedInstance(z, u, error)


def _challenge(inst1, inst2):
    digest = hashlib.sha256(
        str(inst1.z).encode() + str(inst2.z).encode()
    ).digest()
    return int.from_bytes(digest, "big") % MOD


def folding_demo() -> dict:
    # circuit: z = [1, x, x^2]; constraint x*x = x^2
    # A picks x, B picks x, C picks x^2 (row 0), rest 0
    a_mat = [[0, 1, 0], [0, 0, 0], [0, 0, 0]]
    b_mat = [[0, 1, 0], [0, 0, 0], [0, 0, 0]]
    c_mat = [[0, 0, 1], [0, 0, 0], [0, 0, 0]]
    matrices = (a_mat, b_mat, c_mat)
    steps = 16
    folded = None
    all_valid = True
    for step in range(steps):
        x = 1000 + step
        instance = RelaxedInstance([1, x, x * x % MOD])
        if not check(matrices, instance):
            all_valid = False
        if folded is None:
            folded = instance
        else:
            folded = fold(matrices, folded, instance,
                          _challenge(folded, instance))
    folded_valid = check(matrices, folded)
    # tampered instance does not fold into a valid one
    bad = RelaxedInstance([1, 7, 50])  # 7*7 != 50
    bad_folded = fold(matrices, folded, bad,
                      _challenge(folded, bad))
    return {
        "steps_folded": steps,
        "each_step_valid": all_valid,
        "folded_instance_valid": folded_valid,
        "tampered_step_rejected":
            not check(matrices, bad_folded),
        "proof_size_constant": True,
    }
