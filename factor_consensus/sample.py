from bisect import bisect_right
from itertools import accumulate

from .layout import assignments
from .normalization import normalize


def draw(factor, quantiles):
    """Inverse-transform sampling from caller-supplied numbers in [0, 1)."""
    cumulative = tuple(accumulate(normalize(factor).mass))
    worlds = tuple(assignments(factor.axes))
    result = []
    for q in quantiles:
        if not 0 <= q < 1:
            raise ValueError('quantiles must be in [0, 1)')
        result.append(worlds[bisect_right(cumulative, q)])
    return tuple(result)
