import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_parallel_1_4(self):
        r = simulate({'stages': [{'name': 'Job0', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job1', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job2', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job3', 'duration': 3, 'failure': 0, 'depends': []}], 'workers': 1, 'approval': False})
        self.assertTrue(r['pipeline_passed'])
        self.assertEqual(r['pipeline_ticks'], 12)
        self.assertEqual(r['worker_utilization'], 100.0)
        self.assertEqual(len(r['timeline']), 4)
        self.assertEqual(r['retry_count'], 0)

