"""CKKS: approximate arithmetic on encrypted reals.

CKKS encodes real numbers scaled by a large factor
into polynomial coefficients; addition and
multiplication proceed homomorphically, multiplication
squares the scale, and rescaling divides it back -
accepting small approximation error in exchange for
efficient real-number computation. This is the scheme
behind privacy-preserving machine learning inference.
Modeled at the encoding level: scale, multiply,
rescale, measure the error.
"""
SCALE = 2 ** 40


def encode(value: float) -> int:
    return round(value * SCALE)


def decode(encoded: int) -> float:
    return encoded / SCALE


def ckks_demo() -> dict:
    a, b = 3.14159, 2.71828
    enc_a, enc_b = encode(a), encode(b)
    # homomorphic addition: scales match
    sum_decoded = decode(enc_a + enc_b)
    # homomorphic multiplication: scale squares, rescale
    product_rescaled = (enc_a * enc_b) // SCALE
    product_decoded = decode(product_rescaled)
    return {
        "sum": round(sum_decoded, 5),
        "sum_error": abs(sum_decoded - (a + b)),
        "product": round(product_decoded, 5),
        "product_error": abs(product_decoded - a * b),
        "scale_bits": 40,
    }
