"""Minimize the largest dense product by dynamic programming on filled graphs."""
from .inference_plan import cell_count


class SearchBudgetExceeded(ValueError):
    def __init__(self, required, limit):
        self.required = required
        self.limit = limit
        super().__init__(f'optimal planning requires {required} subset states, limit {limit}')


def _graph(scopes, domains):
    neighbors = {axis: set() for axis in domains}
    for scope in scopes:
        for axis in scope:
            neighbors[axis].update(scope)
    for axis, adjacent in neighbors.items():
        adjacent.discard(axis)
    return neighbors


def _bucket(axis, eliminated, neighbors):
    # A fill edge exists iff a path in the original graph has only eliminated
    # internal vertices. This depends on the subset, not the order used to reach it.
    reached = {axis}
    stack = [axis]
    while stack:
        current = stack.pop()
        for other in neighbors[current] - reached:
            reached.add(other)
            if other in eliminated:
                stack.append(other)
    return reached - eliminated


def optimal_order(scopes, keep, domains, max_states):
    if type(max_states) is not int or max_states < 1:
        raise ValueError('max_states must be a positive integer')
    names = tuple(axis for axis in domains if axis not in keep)
    count = 1 << len(names)
    if count > max_states:
        raise SearchBudgetExceeded(count, max_states)
    neighbors = _graph(scopes, domains)
    costs = [None] * count
    choices = [None] * count
    costs[-1] = cell_count(keep, domains)
    for mask in range(count - 2, -1, -1):
        eliminated = {name for i, name in enumerate(names) if mask & (1 << i)}
        for i, name in enumerate(names):
            if name in eliminated:
                continue
            after = mask | (1 << i)
            cells = cell_count(_bucket(name, eliminated, neighbors), domains)
            peak = max(cells, costs[after])
            if costs[mask] is None or peak < costs[mask]:
                costs[mask] = peak
                choices[mask] = (name, after)
    mask = 0
    order = []
    while mask != count - 1:
        name, mask = choices[mask]
        order.append(name)
    return tuple(order), costs[0]
