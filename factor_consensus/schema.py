def collect_axes(factors):
    ordered = {}
    for factor in factors:
        for axis in factor.axes:
            if ordered.setdefault(axis.name, axis) != axis:
                raise ValueError(f'inconsistent state order for {axis.name}')
    return ordered


def positions(axes, names):
    names = tuple(names)
    catalog = {axis.name: i for i, axis in enumerate(axes)}
    if len(set(names)) != len(names) or not set(names) <= catalog.keys():
        raise ValueError('unknown or repeated projection axis')
    return tuple(catalog[name] for name in names)
