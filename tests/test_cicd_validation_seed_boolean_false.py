import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_validation_seed_boolean_false(self):
        with self.assertRaises(ValueError):
            validate({'seed': False})

