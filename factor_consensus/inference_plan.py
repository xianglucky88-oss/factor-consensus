"""A shape-only execution plan for exact inference."""
from dataclasses import dataclass
from math import prod


class FactorBudgetExceeded(ValueError):
    def __init__(self, stage, required, limit):
        self.stage = stage
        self.required = required
        self.limit = limit
        super().__init__(f'{stage} needs {required} factor cells with a limit of {limit}')


@dataclass(frozen=True, slots=True)
class EliminationStep:
    axis: str
    inputs: tuple[int, ...]
    output: int
    product_axes: tuple[str, ...]
    product_cells: int

    @property
    def retained_axes(self):
        return tuple(name for name in self.product_axes if name != self.axis)


@dataclass(frozen=True, slots=True)
class InferencePlan:
    steps: tuple[EliminationStep, ...]
    final_inputs: tuple[int, ...]
    peak_cells: int


def cell_count(scope, domains):
    return prod(domains[name] for name in scope)


def check_budget(stage, count, limit):
    if count > limit:
        raise FactorBudgetExceeded(stage, count, limit)
    return count
