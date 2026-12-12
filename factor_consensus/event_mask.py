from .factor import Factor
from .layout import assignments


def event_mask(factor, predicate):
    mass = tuple(value if predicate(row) else 0 for row, value in zip(assignments(factor.axes), factor.mass))
    return Factor(factor.axes, mass)
