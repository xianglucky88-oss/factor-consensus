from .layout import assignments


def support(factor):
    return tuple(row for row, weight in zip(assignments(factor.axes), factor.mass) if weight)
