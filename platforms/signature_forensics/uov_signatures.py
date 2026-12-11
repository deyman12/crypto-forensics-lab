"""UOV multivariate signatures: easy center, hard outside.

Oil-and-vinegar: variables split into vinegar (chosen
randomly) and oil (solved linearly). The central map
is quadratic but, once vinegar values are fixed, linear
in the oil variables - signing is Gaussian elimination.
Affine scrambles hide the structure; the public key is
a system of quadratic equations whose solving is
NP-hard in general. UOV is a NIST post-quantum
signature candidate: tiny signatures, huge keys.
Toy parameters over GF(2).
"""
import random

N_VINEGAR = 8
N_OIL = 4
N_EQ = 4


def _central_map(vinegar: list, oil: list,
                 coeffs: list) -> list:
    out = []
    for eq in range(N_EQ):
        total = coeffs[eq]["const"]
        for i in range(N_VINEGAR):
            for j in range(N_OIL):
                total ^= coeffs[eq]["vo"][i][j] & vinegar[i] & oil[j]
        for i in range(N_VINEGAR):
            for j in range(i, N_VINEGAR):
                total ^= (coeffs[eq]["vv"][i][j]
                          & vinegar[i] & vinegar[j])
        out.append(total)
    return out


def keygen(rng: random.Random):
    coeffs = []
    for _ in range(N_EQ):
        coeffs.append({
            "const": rng.randrange(2),
            "vo": [[rng.randrange(2) for _ in range(N_OIL)]
                   for _ in range(N_VINEGAR)],
            "vv": [[rng.randrange(2) for _ in range(N_VINEGAR)]
                   for _ in range(N_VINEGAR)],
        })
    return coeffs


def sign(coeffs: list, digest: list,
         rng: random.Random):
    for _attempt in range(100):
        vinegar = [rng.randrange(2)
                   for _ in range(N_VINEGAR)]
        # linear system in oil: A oil = digest - vv part
        matrix = []
        rhs = []
        for eq in range(N_EQ):
            row = []
            for j in range(N_OIL):
                row.append(sum(
                    coeffs[eq]["vo"][i][j] & vinegar[i]
                    for i in range(N_VINEGAR)) % 2)
            base = _central_map(vinegar, [0] * N_OIL,
                                coeffs)[eq]
            matrix.append(row)
            rhs.append(digest[eq] ^ base)
        # Gaussian elimination GF(2)
        aug = [matrix[i][:] + [rhs[i]]
               for i in range(N_EQ)]
        where = [-1] * N_OIL
        row = 0
        for col in range(N_OIL):
            pivot = next((r for r in range(row, N_EQ)
                          if aug[r][col]), None)
            if pivot is None:
                continue
            aug[row], aug[pivot] = aug[pivot], aug[row]
            where[col] = row
            for r in range(N_EQ):
                if r != row and aug[r][col]:
                    aug[r] = [x ^ y for x, y in
                              zip(aug[r], aug[row])]
            row += 1
        if any(w == -1 for w in where):
            continue
        oil = [aug[where[j]][N_OIL] for j in range(N_OIL)]
        return vinegar, oil
    raise RuntimeError("no solution found")


def verify(coeffs: list, digest: list,
           signature) -> bool:
    vinegar, oil = signature
    return _central_map(vinegar, oil, coeffs) == digest


def uov_demo() -> dict:
    rng = random.Random(3)
    coeffs = keygen(rng)
    digest = [1, 0, 1, 1]
    signature = sign(coeffs, digest, rng)
    forged = (signature[0],
              [b ^ 1 for b in signature[1]])
    return {
        "signature_verifies": verify(coeffs, digest,
                                     signature),
        "forged_rejected": not verify(coeffs, digest,
                                      forged),
        "variables": N_VINEGAR + N_OIL,
        "equations": N_EQ,
    }
