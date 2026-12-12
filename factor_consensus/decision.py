from .decision_cost import expected_costs


def best_actions(distribution, actions):
    costs = expected_costs(distribution, actions)
    if not costs:
        raise ValueError('no candidate actions')
    minimum = min(costs.values())
    return minimum, tuple(action for action, cost in costs.items() if cost == minimum)
