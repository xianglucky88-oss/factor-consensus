from .factor import Factor
from .layout import assignments
from .schema import positions


def transpose(factor, order):
    order = tuple(order)
    take = positions(factor.axes, order)
    if len(take) != len(factor.axes):
        raise ValueError('transpose requires the full set of axes')
    reverse = {old: new for new, old in enumerate(take)}
    axes = tuple(factor.axes[i] for i in take)
    mass = tuple(factor.value(tuple(row[reverse[i]] for i in range(len(take)))) for row in assignments(axes))
    return Factor(axes, mass)
