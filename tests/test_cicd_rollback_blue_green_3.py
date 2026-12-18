import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_rollback_blue_green_3(self):
        r = simulate({'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}], 'strategy': 'blue-green', 'instances': 3, 'health_failure': 100, 'rollback': True, 'approval': True})
        d = r['deployment']
        self.assertTrue(r['pipeline_passed'])
        self.assertEqual(d['status'], 'rolled back')
        self.assertEqual(d['new_instances'], 0)
        self.assertEqual(d['old_instances'], 3)
        self.assertEqual(len(d['events']), 2)
        self.assertFalse(d['events'][0]['healthy'])
        self.assertEqual(d['events'][-1]['action'], 'rollback to previous version')
        self.assertEqual(r['total_ticks'], 4)

