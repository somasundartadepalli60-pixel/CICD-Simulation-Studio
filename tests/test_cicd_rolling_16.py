import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_rolling_16(self):
        r = simulate({'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}], 'strategy': 'rolling', 'instances': 16, 'health_failure': 0, 'approval': True})
        d = r['deployment']
        self.assertTrue(r['pipeline_passed'])
        self.assertEqual(d['status'], 'deployed')
        self.assertEqual(d['new_instances'], 16)
        self.assertEqual(d['old_instances'], 0)
        self.assertEqual(len(d['events']), 16)
        self.assertTrue(all(e['batch'] == 1 for e in d['events']))
        self.assertEqual(r['total_ticks'], 18)

