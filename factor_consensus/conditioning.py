from .factor import Factor
from .layout import assignments


def restrict(factor, observed):
    names = [axis.name for axis in factor.axes]
    for axis in factor.axes:
        if axis.name in observed and observed[axis.name] not in axis.states:
            raise ValueError(f'unknown state for {axis.name}')
    axes = tuple(axis for axis in factor.axes if axis.name not in observed)
    mass = []
    for row in assignments(axes):
        values = dict(observed)
        values.update((axis.name, state) for axis, state in zip(axes, row))
        mass.append(factor.value(tuple(values[name] for name in names)))
    return Factor(axes, tuple(mass))
