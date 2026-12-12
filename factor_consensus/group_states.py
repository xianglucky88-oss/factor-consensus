from collections import defaultdict

from .axis import Axis
from .factor import Factor
from .layout import assignments
from .schema import positions


def collapse_states(factor, name, labels):
    i, = positions(factor.axes, (name,))
    source = factor.axes[i]
    if set(labels) != set(source.states):
        raise ValueError('every old state requires a target')
    targets = tuple(dict.fromkeys(labels[state] for state in source.states))
    axes = (*factor.axes[:i], Axis(name, targets), *factor.axes[i + 1:])
    result = defaultdict(int)
    for row, mass in zip(assignments(factor.axes), factor.mass):
        result[(*row[:i], labels[row[i]], *row[i + 1:])] += mass
    return Factor(axes, tuple(result[row] for row in assignments(axes)))
