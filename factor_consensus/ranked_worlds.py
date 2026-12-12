from heapq import nlargest

from .layout import assignments
from .normalization import normalize


def ranked_worlds(factor, limit):
    """Return positive worlds in decreasing mass, retaining input order for ties."""
    if limit < 0:
        raise ValueError('negative rank limit')
    weights = normalize(factor)
    candidates = ((row, mass) for row, mass in zip(assignments(weights.axes), weights.mass) if mass)
    return tuple(nlargest(limit, candidates, key=lambda item: item[1]))
