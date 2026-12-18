import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_failure_propagation_19(self):
        r = simulate({'stages': [{'name': 'Stage0', 'duration': 2, 'failure': 100, 'depends': []}, {'name': 'Stage1', 'duration': 2, 'failure': 0, 'depends': ['Stage0']}, {'name': 'Stage2', 'duration': 2, 'failure': 0, 'depends': ['Stage1']}, {'name': 'Stage3', 'duration': 2, 'failure': 0, 'depends': ['Stage2']}, {'name': 'Stage4', 'duration': 2, 'failure': 0, 'depends': ['Stage3']}, {'name': 'Stage5', 'duration': 2, 'failure': 0, 'depends': ['Stage4']}, {'name': 'Stage6', 'duration': 2, 'failure': 0, 'depends': ['Stage5']}, {'name': 'Stage7', 'duration': 2, 'failure': 0, 'depends': ['Stage6']}, {'name': 'Stage8', 'duration': 2, 'failure': 0, 'depends': ['Stage7']}, {'name': 'Stage9', 'duration': 2, 'failure': 0, 'depends': ['Stage8']}, {'name': 'Stage10', 'duration': 2, 'failure': 0, 'depends': ['Stage9']}, {'name': 'Stage11', 'duration': 2, 'failure': 0, 'depends': ['Stage10']}, {'name': 'Stage12', 'duration': 2, 'failure': 0, 'depends': ['Stage11']}, {'name': 'Stage13', 'duration': 2, 'failure': 0, 'depends': ['Stage12']}, {'name': 'Stage14', 'duration': 2, 'failure': 0, 'depends': ['Stage13']}, {'name': 'Stage15', 'duration': 2, 'failure': 0, 'depends': ['Stage14']}, {'name': 'Stage16', 'duration': 2, 'failure': 0, 'depends': ['Stage15']}, {'name': 'Stage17', 'duration': 2, 'failure': 0, 'depends': ['Stage16']}, {'name': 'Stage18', 'duration': 2, 'failure': 0, 'depends': ['Stage17']}], 'workers': 4, 'retries': 0})
        self.assertFalse(r['pipeline_passed'])
        self.assertEqual(r['states']['Stage0'], 'failed')
        self.assertEqual(list(r['states'].values()).count('skipped'), 18)
        self.assertEqual(sum(r['attempts'].values()), 1)
        self.assertEqual(r['pipeline_ticks'], 2)
        self.assertEqual(r['deployment']['status'], 'not started')

