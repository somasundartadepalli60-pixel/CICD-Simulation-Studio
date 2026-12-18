import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_retry_1_10(self):
        r = simulate({'stages': [{'name': 'Build', 'duration': 10, 'failure': 100, 'depends': []}], 'workers': 1, 'retries': 1})
        self.assertFalse(r['pipeline_passed'])
        self.assertEqual(r['states']['Build'], 'failed')
        self.assertEqual(r['attempts']['Build'], 2)
        self.assertEqual(r['retry_count'], 1)
        self.assertEqual(r['pipeline_ticks'], 20)
        self.assertEqual(r['deployment']['status'], 'not started')

