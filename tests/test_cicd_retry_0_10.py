import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_retry_0_10(self):
        r = simulate({'stages': [{'name': 'Build', 'duration': 10, 'failure': 100, 'depends': []}], 'workers': 1, 'retries': 0})
        self.assertFalse(r['pipeline_passed'])
        self.assertEqual(r['states']['Build'], 'failed')
        self.assertEqual(r['attempts']['Build'], 1)
        self.assertEqual(r['retry_count'], 0)
        self.assertEqual(r['pipeline_ticks'], 10)
        self.assertEqual(r['deployment']['status'], 'not started')

