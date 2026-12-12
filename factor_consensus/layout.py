from itertools import product
from math import prod


def assignments(axes):
    return product(*(axis.states for axis in axes))


def offsets(axes):
    """Rightmost axis changes fastest."""
    return tuple(prod(len(axis.states) for axis in axes[i + 1:]) for i in range(len(axes)))


def position(axes, states):
    if len(states) != len(axes):
        raise ValueError('assignment has the wrong arity')
    return sum(axis.states.index(state) * stride for axis, state, stride in zip(axes, states, offsets(axes)))
