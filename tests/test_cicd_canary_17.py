import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_canary_17(self):
        r = simulate({'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}], 'strategy': 'canary', 'instances': 17, 'health_failure': 0, 'approval': True})
        d = r['deployment']
        self.assertEqual(d['status'], 'deployed')
        self.assertEqual(d['new_instances'], 17)
        self.assertEqual(d['old_instances'], 0)
        self.assertEqual([e['batch'] for e in d['events']], [2, 15])
        self.assertEqual(r['total_ticks'], 4)

