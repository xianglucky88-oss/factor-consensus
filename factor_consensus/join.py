from math import prod

from .factor import Factor
from .layout import assignments
from .schema import collect_axes, positions


def multiply(factors):
    factors = tuple(factors)
    axes = tuple(collect_axes(factors).values())
    indices = [positions(axes, (a.name for a in factor.axes)) for factor in factors]
    mass = tuple(prod(f.value(tuple(row[i] for i in take)) for f, take in zip(factors, indices))
                 for row in assignments(axes))
    return Factor(axes, mass)
