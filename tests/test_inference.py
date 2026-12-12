from fractions import Fraction as F
from unittest import TestCase

from factor_consensus import (Axis, Factor, collapse_states, conditional_rows, credible_set,
                              evidence_probability, independent, mixture, posterior, predict,
                              update_belief, value_of_observation)
from factor_consensus.kl_divergence import kl_divergence
from factor_consensus.mutual_information import mutual_information
from factor_consensus.sample import draw


class InferenceTest(TestCase):
    def setUp(self):
        self.x = Axis('x', ('a', 'b'))
        self.y = Axis('y', ('c', 'd'))
        self.joint = Factor((self.x, self.y), (1, 3, 2, 2))

    def test_posterior_and_evidence(self):
        self.assertEqual(posterior([self.joint], ['x'], {'y': 'c'}).mass, (F(1, 3), F(2, 3)))
        self.assertEqual(evidence_probability([self.joint], {'y': 'c'}), F(3, 8))
        self.assertEqual(update_belief([self.joint], ['x'], {'y': {'c': 1, 'd': 0}}).mass,
                         (F(1, 3), F(2, 3)))

    def test_conditionals_and_information(self):
        empty = Factor((self.x,self.y), (1, 0, 0, 0))
        self.assertIsNone(conditional_rows(empty, ['x'])[('b',)])
        self.assertFalse(independent(self.joint, ['x']))
        self.assertGreater(mutual_information(self.joint, ['x'], ['y']), 0)
        self.assertEqual(kl_divergence(self.joint, self.joint), 0)

    def test_mixture_collapse_and_coverage(self):
        self.assertEqual(mixture([(1, Factor((self.x,), (10, 0))),
                                  (1, Factor((self.x,), (0, 1)))]).mass, (F(1, 2), F(1, 2)))
        self.assertEqual(collapse_states(self.joint, 'x', {'a':'z','b':'z'}).mass, (3, 5))
        self.assertEqual(credible_set(self.joint, F(1, 2)), ((('a', 'd'), ('b', 'c'), ('b', 'd')), F(7, 8)))

    def test_policy_and_prediction(self):
        self.assertEqual(value_of_observation(self.joint, ['x'], {'c': (0, 1), 'd': (1, 0)}), 0)
        self.assertEqual(predict([1, 0], [[(0, 1), (1, 0)]])[-1], (0, 1))
        self.assertEqual(draw(Factor((self.x,), (0, 2)), [0]), (('b',),))
