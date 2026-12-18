import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_canary_16(self):
        r = simulate({'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}], 'strategy': 'canary', 'instances': 16, 'health_failure': 0, 'approval': True})
        d = r['deployment']
        self.assertEqual(d['status'], 'deployed')
        self.assertEqual(d['new_instances'], 16)
        self.assertEqual(d['old_instances'], 0)
        self.assertEqual([e['batch'] for e in d['events']], [2, 14])
        self.assertEqual(r['total_ticks'], 4)

