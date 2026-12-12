from .join import multiply
from .projection import project


def reduce_factors(factors, keep):
    remaining = list(factors)
    names = dict.fromkeys(a.name for f in remaining for a in f.axes if a.name not in keep)
    for name in names:
        parents = [f for f in remaining if any(a.name == name for a in f.axes)]
        remaining = [f for f in remaining if all(a.name != name for a in f.axes)]
        block = multiply(parents)
        remaining.append(project(block, (a.name for a in block.axes if a.name != name)))
    return project(multiply(remaining), keep)
