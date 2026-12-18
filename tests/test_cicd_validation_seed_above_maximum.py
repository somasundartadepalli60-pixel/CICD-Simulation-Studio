import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_validation_seed_above_maximum(self):
        with self.assertRaises(ValueError):
            validate({'seed': 2147483648})

