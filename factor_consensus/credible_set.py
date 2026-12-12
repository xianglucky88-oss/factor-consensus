from fractions import Fraction

from .ranked_worlds import ranked_worlds


def credible_set(factor, level):
    """Include the entire boundary tie to make the set independent of tie ordering."""
    threshold = Fraction(level)
    if not 0 < threshold <= 1:
        raise ValueError('level must be in (0, 1]')
    mass, edge = Fraction(), None
    result = []
    for row, weight in ranked_worlds(factor, len(factor.mass)):
        if mass >= threshold and weight != edge:
            break
        result.append(row)
        mass += weight
        edge = weight
    return tuple(result), mass
