import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_canary_9(self):
        r = simulate({'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}], 'strategy': 'canary', 'instances': 9, 'health_failure': 0, 'approval': True})
        d = r['deployment']
        self.assertEqual(d['status'], 'deployed')
        self.assertEqual(d['new_instances'], 9)
        self.assertEqual(d['old_instances'], 0)
        self.assertEqual([e['batch'] for e in d['events']], [1, 8])
        self.assertEqual(r['total_ticks'], 4)

