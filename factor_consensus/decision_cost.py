from fractions import Fraction

from .normalization import normalize


def expected_costs(distribution, actions):
    weights = normalize(distribution).mass
    results = {}
    for action, losses in actions.items():
        losses = tuple(map(Fraction, losses))
        if len(losses) != len(weights):
            raise ValueError('cost vector does not cover the outcome space')
        results[action] = sum(w * loss for w, loss in zip(weights, losses))
    return results
