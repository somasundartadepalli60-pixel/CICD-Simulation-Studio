import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_parallel_1_20(self):
        r = simulate({'stages': [{'name': 'Job0', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job1', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job2', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job3', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job4', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job5', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job6', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job7', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job8', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job9', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job10', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job11', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job12', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job13', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job14', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job15', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job16', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job17', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job18', 'duration': 3, 'failure': 0, 'depends': []}, {'name': 'Job19', 'duration': 3, 'failure': 0, 'depends': []}], 'workers': 1, 'approval': False})
        self.assertTrue(r['pipeline_passed'])
        self.assertEqual(r['pipeline_ticks'], 60)
        self.assertEqual(r['worker_utilization'], 100.0)
        self.assertEqual(len(r['timeline']), 20)
        self.assertEqual(r['retry_count'], 0)

