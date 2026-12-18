import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_strategy_comparison_11(self):
        results = compare({'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}], 'instances': 11, 'health_failure': 0, 'approval': True})
        r = {item['name']: item['result'] for item in results}
        self.assertEqual(set(r), {'rolling', 'blue-green', 'canary'})
        for result in r.values():
            self.assertEqual(result['deployment']['status'], 'deployed')
            self.assertEqual(result['deployment']['new_instances'], 11)
        self.assertLessEqual(r['blue-green']['total_ticks'], r['rolling']['total_ticks'])
        self.assertLessEqual(r['canary']['total_ticks'], r['rolling']['total_ticks'])

