from .factor import Factor


def normalize(factor):
    total = sum(factor.mass)
    if total == 0:
        raise ValueError('evidence has zero mass')
    return Factor(factor.axes, tuple(value / total for value in factor.mass))
