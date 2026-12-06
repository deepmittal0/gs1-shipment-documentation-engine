import unittest
from gs1_validate import valid,check_digit
class TestGS1(unittest.TestCase):
    def test_gtin(self): self.assertTrue(valid("4006381333931"))
    def test_bad(self): self.assertFalse(valid("4006381333932"))
    def test_sscc(self): self.assertTrue(valid("12345678901234567"+check_digit("12345678901234567")))
    def test_length(self): self.assertFalse(valid("123"))
    def test_alpha(self): self.assertFalse(valid("a"*18))
    def test_empty(self):
        with self.assertRaises(ValueError): check_digit("")
