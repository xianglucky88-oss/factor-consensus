from itertools import combinations, permutations
from math import prod
from random import Random
from unittest import TestCase
from unittest.mock import patch

from factor_consensus import (Axis, Factor, FactorBudgetExceeded, SearchBudgetExceeded,
                              bounded_posterior, posterior)
from factor_consensus.elimination_order import choose_plan


def peak_by_simulation(scopes, order, keep, domains):
    active = list(map(set, scopes))
    largest = prod(domains[name] for name in keep)
    for name in order:
        bucket = set().union(*(scope for scope in active if name in scope))
        largest = max(largest, prod(domains[key] for key in bucket))
        active = [scope for scope in active if name not in scope] + [bucket - {name}]
    return largest


class OptimalOrderTest(TestCase):
    def test_greedy_can_fail_a_feasible_budget(self):
        a, b, c, d = [Axis(name, tuple(map(str, range(size))))
                      for name, size in zip('abcd', (3, 3, 2, 5))]
        factors = [Factor((i, j), tuple(range(1, 1 + len(i.states) * len(j.states))))
                   for i in (a, b) for j in (c, d)]
        with self.assertRaises(FactorBudgetExceeded) as greedy:
            bounded_posterior(factors, 'd', max_cells=30)
        self.assertEqual(greedy.exception.required, 45)
        result, plan = bounded_posterior(factors, 'd', max_cells=30, max_states=8)
        self.assertEqual(plan.peak_cells, 30)
        self.assertEqual(result, posterior(factors, 'd'))
        with self.assertRaises(FactorBudgetExceeded) as failure:
            bounded_posterior(factors, 'd', max_cells=29, max_states=8)
        self.assertEqual(failure.exception.required, 30)

    def test_against_every_elimination_order_on_small_hypergraphs(self):
        rng = Random(817)
        names = 'abcdef'
        for _ in range(32):
            sizes = {name: rng.randrange(1, 5) for name in names}
            scopes = [(name,) for name in names]
            scopes += [edge for edge in combinations(names, 3) if rng.random() < .2]
            keep = set('f')
            best = min(peak_by_simulation(scopes, order, keep, sizes)
                       for order in permutations('abcde'))
            plan = choose_plan(scopes, keep, sizes, best, max_states=32)
            self.assertEqual(plan.peak_cells, best)
            self.assertEqual(peak_by_simulation(scopes, [s.axis for s in plan.steps], keep, sizes), best)

    def test_search_limit_precedes_any_tensor_operations(self):
        factors = [Factor((Axis(name, ('u', 'v')),), (2, 3)) for name in 'abc']
        with patch('factor_consensus.bounded_posterior.restrict') as restrict:
            with self.assertRaises(SearchBudgetExceeded) as failure:
                bounded_posterior(factors, (), max_cells=2, max_states=7)
            self.assertEqual(failure.exception.required, 8)
            restrict.assert_not_called()
        result, plan = bounded_posterior(factors, 'a', {'b': 'u', 'c': 'v'}, max_cells=2, max_states=1)
        self.assertEqual(result, posterior(factors, 'a'))
        self.assertEqual(plan.steps, ())

    def test_long_chain_has_exact_closed_form_under_four_cell_limit(self):
        # For transition weights [[3, 1], [1, 3]], the probability difference
        # decays by 1/2 per edge. A full joint table would have 2**129 entries.
        from fractions import Fraction
        axes = [Axis('x' + str(i), ('off', 'on')) for i in range(129)]
        model = [Factor((a, b), (3, 1, 1, 3)) for a, b in zip(axes, axes[1:])]
        answer, plan = bounded_posterior(model, ['x128'], {'x0': 'off'}, max_cells=4)
        difference = Fraction(1, 2 ** 128)
        self.assertEqual(answer.mass, ((1 + difference) / 2, (1 - difference) / 2))
        self.assertEqual((len(plan.steps), plan.peak_cells), (127, 4))
