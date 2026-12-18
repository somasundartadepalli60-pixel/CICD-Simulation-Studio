import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_retry_3_10(self):
        r = simulate({'stages': [{'name': 'Build', 'duration': 10, 'failure': 100, 'depends': []}], 'workers': 1, 'retries': 3})
        self.assertFalse(r['pipeline_passed'])
        self.assertEqual(r['states']['Build'], 'failed')
        self.assertEqual(r['attempts']['Build'], 4)
        self.assertEqual(r['retry_count'], 3)
        self.assertEqual(r['pipeline_ticks'], 40)
        self.assertEqual(r['deployment']['status'], 'not started')

