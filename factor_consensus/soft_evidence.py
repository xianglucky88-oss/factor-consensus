from .factor import Factor
from .posterior import posterior
from .schema import collect_axes


def update_belief(factors, keep, likelihoods):
    """Treat relative observation likelihoods as unary evidence factors."""
    factors = tuple(factors)
    axes = collect_axes(factors)
    extra = []
    for name, weights in likelihoods.items():
        if name not in axes:
            raise ValueError(f'unknown evidence axis {name}')
        axis = axes[name]
        if set(weights) != set(axis.states):
            raise ValueError('likelihoods must cover all states')
        extra.append(Factor((axis,), tuple(weights[state] for state in axis.states)))
    return posterior((*factors, *extra), keep)
