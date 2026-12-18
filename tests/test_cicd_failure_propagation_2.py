import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_failure_propagation_2(self):
        r = simulate({'stages': [{'name': 'Stage0', 'duration': 2, 'failure': 100, 'depends': []}, {'name': 'Stage1', 'duration': 2, 'failure': 0, 'depends': ['Stage0']}], 'workers': 4, 'retries': 0})
        self.assertFalse(r['pipeline_passed'])
        self.assertEqual(r['states']['Stage0'], 'failed')
        self.assertEqual(list(r['states'].values()).count('skipped'), 1)
        self.assertEqual(sum(r['attempts'].values()), 1)
        self.assertEqual(r['pipeline_ticks'], 2)
        self.assertEqual(r['deployment']['status'], 'not started')

