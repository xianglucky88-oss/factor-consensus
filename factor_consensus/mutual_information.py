from .entropy import entropy_bits
from .projection import project


def mutual_information(factor, left, right):
    left, right = tuple(left), tuple(right)
    if set(left) & set(right):
        raise ValueError('information groups overlap')
    return max(0.0, entropy_bits(project(factor, left)) + entropy_bits(project(factor, right))
               - entropy_bits(project(factor, left + right)))
