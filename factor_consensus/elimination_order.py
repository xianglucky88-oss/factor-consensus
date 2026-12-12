"""Choose elimination steps using their projected dense table sizes."""
from .optimal_order import optimal_order
from .inference_plan import EliminationStep, InferencePlan, cell_count, check_budget


def _union(scopes):
    return tuple(dict.fromkeys(name for scope in scopes for name in scope))


def _candidates(active, names, domains, next_id):
    # Build the incidence list once for this stage, keeping the live-factor order.
    uses = {name: [] for name in names}
    for slot, scope in active.items():
        for name in scope:
            if name in uses:
                uses[name].append(slot)
    for name, inputs in uses.items():
        product_axes = _union(active[slot] for slot in inputs)
        cells = cell_count(product_axes, domains)
        yield EliminationStep(name, tuple(inputs), next_id, product_axes, cells)


def choose_plan(scopes, keep, domains, limit, max_states=None):
    active = dict(enumerate(scopes))
    pending = dict.fromkeys(name for name in domains if name not in keep)
    peak = max((check_budget(f'conditioned factor {slot}', cell_count(scope, domains), limit)
                for slot, scope in active.items()), default=0)
    order = None
    if max_states is not None:
        order, optimum = optimal_order(scopes, keep, domains, max_states)
        check_budget('minimum peak', max(peak, optimum), limit)
    steps = []
    while pending:
        next_id = len(scopes) + len(steps)
        if order is None:
            chosen = min(_candidates(active, pending, domains, next_id),
                         key=lambda step: (step.product_cells, step.product_cells // domains[step.axis]))
        else:
            axis = order[len(steps)]
            chosen = next(_candidates(active, (axis,), domains, next_id))
        peak = max(peak, check_budget(f'eliminate {chosen.axis}', chosen.product_cells, limit))
        for slot in chosen.inputs:
            del active[slot]
        active[chosen.output] = chosen.retained_axes
        del pending[chosen.axis]
        steps.append(chosen)
    final_cells = check_budget('output', cell_count(_union(active.values()), domains), limit)
    return InferencePlan(tuple(steps), tuple(active), max(peak, final_cells))
