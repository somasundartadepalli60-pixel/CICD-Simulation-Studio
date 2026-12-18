import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_validation_retries_fractional(self):
        with self.assertRaises(ValueError):
            validate({'retries': 1.5})

