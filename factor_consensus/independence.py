from .factor_order import transpose
from .join import multiply
from .normalization import normalize
from .projection import project


def independent(factor, left):
    left = tuple(left)
    names = tuple(a.name for a in factor.axes)
    right = tuple(name for name in names if name not in left)
    distribution = normalize(factor)
    product = multiply((project(distribution, left), project(distribution, right)))
    return distribution == transpose(product, names)
