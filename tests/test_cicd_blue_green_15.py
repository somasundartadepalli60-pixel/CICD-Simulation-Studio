import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_blue_green_15(self):
        r = simulate({'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}], 'strategy': 'blue-green', 'instances': 15, 'health_failure': 0, 'approval': True})
        d = r['deployment']
        self.assertEqual(d['status'], 'deployed')
        self.assertEqual(d['new_instances'], 15)
        self.assertEqual(d['old_instances'], 0)
        self.assertEqual(len(d['events']), 1)
        self.assertEqual(d['events'][0]['batch'], 15)
        self.assertEqual(r['total_ticks'], 3)

