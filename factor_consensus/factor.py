from dataclasses import dataclass
from fractions import Fraction
from math import prod

from .axis import Axis
from .layout import position


@dataclass(frozen=True, slots=True)
class Factor:
    """A dense, nonnegative factor with exact rational entries."""
    axes: tuple[Axis, ...]
    mass: tuple[Fraction, ...]

    def __post_init__(self):
        axes = tuple(self.axes)
        mass = tuple(map(Fraction, self.mass))
        if len({a.name for a in axes}) != len(axes):
            raise ValueError('axis names must be unique')
        if len(mass) != prod(len(a.states) for a in axes) or any(x < 0 for x in mass):
            raise ValueError('invalid factor size or mass')
        object.__setattr__(self, 'axes', axes)
        object.__setattr__(self, 'mass', mass)

    def value(self, states):
        return self.mass[position(self.axes, states)]
