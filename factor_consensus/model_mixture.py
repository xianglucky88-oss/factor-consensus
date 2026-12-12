from fractions import Fraction

from .factor import Factor
from .normalization import normalize


def mixture(weighted_distributions):
    items = [(Fraction(weight), f) for weight, f in weighted_distributions]
    if not items or any(weight < 0 for weight, _ in items):
        raise ValueError('mixture needs nonnegative weights')
    axes = items[0][1].axes
    if any(f.axes != axes for _, f in items):
        raise ValueError('mixture components must share axes and state order')
    components = [(weight, normalize(f)) for weight, f in items if weight]
    mass = tuple(sum(weight * f.mass[i] for weight, f in components)
                 for i in range(len(items[0][1].mass)))
    return normalize(Factor(axes, mass))
