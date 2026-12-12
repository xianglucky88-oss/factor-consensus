from fractions import Fraction

from .conditioning import restrict
from .elimination import reduce_factors
from .schema import collect_axes


def evidence_probability(factors, observed):
    factors = tuple(factors)
    if not observed.keys() <= collect_axes(factors).keys():
        raise ValueError('unknown evidence axis')
    total, = reduce_factors(factors, ()).mass
    if not total:
        raise ValueError('model has zero mass')
    matched, = reduce_factors((restrict(f, observed) for f in factors), ()).mass
    return Fraction(matched, total)
