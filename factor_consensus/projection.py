from collections import defaultdict

from .factor import Factor
from .layout import assignments
from .schema import positions


def project(factor, keep):
    indices = positions(factor.axes, keep)
    axes = tuple(factor.axes[i] for i in indices)
    totals = defaultdict(int)
    for row, mass in zip(assignments(factor.axes), factor.mass):
        totals[tuple(row[i] for i in indices)] += mass
    return Factor(axes, tuple(totals[row] for row in assignments(axes)))
