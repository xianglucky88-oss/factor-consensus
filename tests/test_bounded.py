from fractions import Fraction
from unittest import TestCase
from unittest.mock import patch

from factor_consensus import Axis, Factor, FactorBudgetExceeded, bounded_posterior, posterior


class BoundedPosteriorTest(TestCase):
    def test_center_first_in_input_can_be_left_for_last(self):
        center = Axis('center', ('0', '1'))
        leaves = [Axis(f'leaf{i}', ('0', '1')) for i in range(5)]
        model = [Factor((center, leaf), (2, i + 1, 1, 4)) for i, leaf in enumerate(leaves)]
        result, plan = bounded_posterior(model, ['leaf4'], max_cells=4)
        self.assertEqual(result, posterior(model, ['leaf4']))
        self.assertEqual([step.axis for step in plan.steps], ['leaf0', 'leaf1', 'leaf2', 'leaf3', 'center'])
        self.assertEqual(plan.peak_cells, 4)

    def test_preflight_checks_join_and_output_before_materializing(self):
        axes = [Axis(name, tuple('012')) for name in 'abc']
        model = [Factor((axes[i], axes[(i + 1) % 3]), (1,) * 9) for i in range(3)]
        for keep, stage in [(('b', 'a'), 'eliminate c'), (('b', 'a', 'c'), 'output')]:
            with patch('factor_consensus.bounded_posterior.restrict') as restrict:
                with self.assertRaises(FactorBudgetExceeded) as error:
                    bounded_posterior(model, keep, max_cells=9)
                restrict.assert_not_called()
            self.assertEqual((error.exception.stage, error.exception.required), (stage, 27))

    def test_observed_axes_reduce_cells_and_output_order_is_exact(self):
        a, b, c = [Axis(name, ('x', 'y')) for name in 'abc']
        model = [Factor((a, b, c), (1, 2, 3, 4, 2, 1, 3, 1))]
        result, plan = bounded_posterior(model, ['c', 'a'], {'b': 'y'}, max_cells=4)
        self.assertEqual(result.axes, (c, a))
        self.assertEqual(result.mass, (Fraction(3, 11), Fraction(3, 11), Fraction(4, 11), Fraction(1, 11)))
        self.assertEqual(plan.peak_cells, 4)
        with self.assertRaises(ValueError):
            bounded_posterior(model, ['a'], {'b': 'z'}, max_cells=1)
