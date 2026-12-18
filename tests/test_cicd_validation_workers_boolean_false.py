import unittest
from engine import simulate, validate, compare


class CICDRegression(unittest.TestCase):
    def test_validation_workers_boolean_false(self):
        with self.assertRaises(ValueError):
            validate({'workers': False})

