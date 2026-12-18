import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_sequential_pipeline_5(self):
        r = simulate({'stages': [{'name': 'Stage0', 'duration': 2, 'failure': 0, 'depends': []}, {'name': 'Stage1', 'duration': 2, 'failure': 0, 'depends': ['Stage0']}, {'name': 'Stage2', 'duration': 2, 'failure': 0, 'depends': ['Stage1']}, {'name': 'Stage3', 'duration': 2, 'failure': 0, 'depends': ['Stage2']}, {'name': 'Stage4', 'duration': 2, 'failure': 0, 'depends': ['Stage3']}], 'workers': 4, 'approval': False})
        self.assertTrue(r['pipeline_passed'])
        self.assertEqual(r['pipeline_ticks'], 10)
        self.assertEqual(r['worker_utilization'], 25.0)
        self.assertEqual(r['retry_count'], 0)
        self.assertTrue(all(s == 'passed' for s in r['states'].values()))
        self.assertEqual(r['deployment']['status'], 'awaiting approval')

