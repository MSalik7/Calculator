import unittest
from decimal import Decimal
from calculator.evaluator import Evaluator

class TestEvaluator(unittest.TestCase):
    def setUp(self):
        self.evaluator = Evaluator()

    def test_basic_operations(self):
        self.assertEqual(self.evaluator.evaluate("1+2"), Decimal('3'))
        self.assertEqual(self.evaluator.evaluate("5-3"), Decimal('2'))
        self.assertEqual(self.evaluator.evaluate("2*4"), Decimal('8'))
        self.assertEqual(self.evaluator.evaluate("8/2"), Decimal('4'))

    def test_parentheses(self):
        self.assertEqual(self.evaluator.evaluate("(1+2)*3"), Decimal('9'))
        self.assertEqual(self.evaluator.evaluate("1+(2*3)"), Decimal('7'))
        self.assertEqual(self.evaluator.evaluate("((1+2)*3)-1"), Decimal('8'))

    def test_unary_minus(self):
        self.assertEqual(self.evaluator.evaluate("-5+3"), Decimal('-2'))
        self.assertEqual(self.evaluator.evaluate("10 * (-2)"), Decimal('-20'))
        self.assertEqual(self.evaluator.evaluate("-(1+2)"), Decimal('-3'))
        
    def test_decimals(self):
        self.assertAlmostEqual(self.evaluator.evaluate("0.1+0.2"), Decimal('0.3'))
        self.assertAlmostEqual(self.evaluator.evaluate("2.5*2"), Decimal('5.0'))
        
    def test_mixed_operations(self):
        self.assertEqual(self.evaluator.evaluate("10-4*2+5"), Decimal('7'))
        self.assertEqual(self.evaluator.evaluate("1+2*3/6"), Decimal('2'))

    def test_edge_cases(self):
        self.assertIn("Error: Division by zero", self.evaluator.evaluate("1/0"))
        self.assertIn("Error: Mismatched parentheses", self.evaluator.evaluate("((1+2)"))
        self.assertIn("Error: Mismatched parentheses", self.evaluator.evaluate("(1+2))"))
        self.assertIn("Error: Unknown token", self.evaluator.evaluate("1+2a"))
        
if __name__ == '__main__':
    unittest.main()