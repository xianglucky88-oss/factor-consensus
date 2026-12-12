"""Budget-aware posterior queries with inspectable elimination plans."""
from .conditioning import restrict
from .elimination_order import choose_plan
from .planned_execution import execute_plan
from .schema import collect_axes, positions


def bounded_posterior(factors, keep, observed=None, *, max_cells, max_states=None):
    """Return (posterior, plan), bounding the size of each materialized factor."""
    if type(max_cells) is not int or max_cells < 1:
        raise ValueError('max_cells must be a positive integer')
    factors, keep = tuple(factors), tuple(keep)
    observed = {} if observed is None else dict(observed)
    axes = collect_axes(factors)
    positions(tuple(axes.values()), keep)
    _check_observations(axes, keep, observed)
    domains = {name: len(axis.states) for name, axis in axes.items() if name not in observed}
    scopes = tuple(tuple(axis.name for axis in factor.axes if axis.name in domains) for factor in factors)
    plan = choose_plan(scopes, set(keep), domains, max_cells, max_states)
    conditioned = (restrict(factor, observed) for factor in factors)
    return execute_plan(plan, conditioned, keep), plan


def _check_observations(axes, keep, observed):
    if not observed.keys() <= axes.keys() or observed.keys() & set(keep):
        raise ValueError('invalid evidence axes')
    for name, value in observed.items():
        if value not in axes[name].states:
            raise ValueError(f'unknown state for {name}')
