"""FRI: proving a function is close to a low-degree polynomial.

FRI folds a polynomial in half each round:
p_even(x^2) + beta * p_odd(x^2), with verifier
challenge beta, until a constant remains. If the
original evaluations were far from any low-degree
polynomial, folding preserves that distance with high
probability, so spot-checking a few positions across
rounds (against Merkle commitments) convinces the
verifier. This is the engine inside STARKs.
"""
MOD = 2 ** 61 - 1


def evaluate(coeffs: list, x: int) -> int:
    return sum(c * pow(x, i, MOD)
               for i, c in enumerate(coeffs)) % MOD


def fold(coeffs: list, beta: int) -> list:
    half = len(coeffs) // 2
    return [(coeffs[2 * i] + beta * coeffs[2 * i + 1])
            % MOD for i in range(half)]


def fri_demo() -> dict:
    # degree-7 polynomial, fold to constant in 3 rounds
    coeffs = [3, 1, 4, 1, 5, 9, 2, 6]
    betas = [11, 22, 33]
    current = list(coeffs)
    degrees = [len(current) - 1]
    for beta in betas:
        current = fold(current, beta)
        degrees.append(len(current) - 1)
    # consistency: folded poly at x^2 relates to original
    # evaluations at x and -x
    x = 7
    beta = betas[0]
    folded_once = fold(coeffs, beta)
    lhs = evaluate(folded_once, x * x % MOD)
    # p(x) = even(x^2) + x*odd(x^2); p(-x) = even - x*odd
    px = evaluate(coeffs, x)
    pnx = evaluate(coeffs, MOD - x)
    even = (px + pnx) * pow(2, -1, MOD) % MOD
    odd = (px - pnx) * pow(2 * x, -1, MOD) % MOD
    rhs = (even + beta * odd) % MOD
    return {
        "degrees": degrees,
        "final_constant": current[0],
        "fold_consistency": lhs == rhs,
        "rounds": len(betas),
    }
