import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_approval_blue_green_20(self):
        r = simulate({'stages': [{'name': 'Build', 'duration': 3, 'failure': 0}], 'strategy': 'blue-green', 'instances': 20, 'health_failure': 0, 'approval': False})
        d = r['deployment']
        self.assertTrue(r['pipeline_passed'])
        self.assertEqual(d['status'], 'awaiting approval')
        self.assertEqual(d['new_instances'], 0)
        self.assertEqual(d['old_instances'], 20)
        self.assertEqual(d['events'], [])
        self.assertEqual(r['pipeline_ticks'], r['total_ticks'])

