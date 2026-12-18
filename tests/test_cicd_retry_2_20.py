import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_retry_2_20(self):
        r = simulate({'stages': [{'name': 'Build', 'duration': 20, 'failure': 100, 'depends': []}], 'workers': 1, 'retries': 2})
        self.assertFalse(r['pipeline_passed'])
        self.assertEqual(r['states']['Build'], 'failed')
        self.assertEqual(r['attempts']['Build'], 3)
        self.assertEqual(r['retry_count'], 2)
        self.assertEqual(r['pipeline_ticks'], 60)
        self.assertEqual(r['deployment']['status'], 'not started')

