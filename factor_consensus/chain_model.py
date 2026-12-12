from fractions import Fraction


def stochastic(weights, length):
    values = tuple(map(Fraction, weights))
    if len(values) != length or any(v < 0 for v in values) or sum(values) != 1:
        raise ValueError('stochastic vector must have unit mass and the expected length')
    return values
