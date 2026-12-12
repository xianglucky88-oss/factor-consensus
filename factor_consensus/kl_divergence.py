from math import fsum, inf, log2

from .normalization import normalize


def kl_divergence(reference, candidate):
    if reference.axes != candidate.axes:
        raise ValueError('distributions use different coordinates')
    p, q = normalize(reference).mass, normalize(candidate).mass
    if any(a and not b for a, b in zip(p, q)):
        return inf
    ratios = ((a, a / b) for a, b in zip(p, q) if a)
    return max(0.0, fsum(float(a) * (log2(r.numerator) - log2(r.denominator)) for a, r in ratios))
