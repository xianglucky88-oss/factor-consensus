from math import fsum, log2

from .normalization import normalize


def entropy_bits(factor):
    """Shannon entropy in bits. Evaluate log ratios without underflow."""
    weights = normalize(factor).mass
    return fsum(float(p) * (log2(p.denominator) - log2(p.numerator)) for p in weights if p)
