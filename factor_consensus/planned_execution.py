"""Evaluate a preflighted elimination plan using exact factor operations."""
from .join import multiply
from .normalization import normalize
from .projection import project


def execute_plan(plan, factors, keep):
    live = dict(enumerate(factors))
    for step in plan.steps:
        inputs = tuple(live.pop(slot) for slot in step.inputs)
        live[step.output] = _contract(inputs, step.retained_axes)
    return normalize(_contract((live[slot] for slot in plan.final_inputs), keep))


def _contract(inputs, retain):
    return project(multiply(inputs), retain)
