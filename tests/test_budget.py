"""Behavioral contract for the assignment, including normal, empty and malformed cases."""
import subprocess
import sys
import unittest
from pathlib import Path
from budget import calculate_remaining, money, parse_cents
ROOT = Path(__file__).resolve().parents[1]

class BudgetTests(unittest.TestCase):
    def test_parse_integer(self): self.assertEqual(parse_cents("1200"), 1200)
    def test_parse_zero(self): self.assertEqual(parse_cents("0"), 0)
    def test_parse_whitespace(self): self.assertEqual(parse_cents(" 1200 "), 1200)
    def test_parse_empty(self):
        with self.assertRaises(ValueError): parse_cents("")
    def test_parse_blank(self):
        with self.assertRaises(ValueError): parse_cents("   ")
    def test_parse_negative(self):
        with self.assertRaises(ValueError): parse_cents("-100")
    def test_parse_decimal(self):
        with self.assertRaises(ValueError): parse_cents("12.50")
    def test_parse_letters(self):
        with self.assertRaises(ValueError): parse_cents("twelve")
    def test_parse_scientific(self):
        with self.assertRaises(ValueError): parse_cents("1e3")
    def test_parse_oversized(self):
        with self.assertRaises(ValueError): parse_cents("1234567890123")
    def test_one_expense(self): self.assertEqual(calculate_remaining(10000, [1200]), 8800)
    def test_multiple_expenses(self): self.assertEqual(calculate_remaining(10000, [1200,2300]), 6500)
    def test_no_expenses(self): self.assertEqual(calculate_remaining(10000, []), 10000)
    def test_exact_budget(self): self.assertEqual(calculate_remaining(3500, [1200,2300]), 0)
    def test_deficit(self): self.assertEqual(calculate_remaining(1000, [1200]), -200)
    def test_negative_function_input(self):
        with self.assertRaises(ValueError): calculate_remaining(-1, [])
    def test_boolean_function_input(self):
        with self.assertRaises(ValueError): calculate_remaining(True, [])
    def test_money_padded(self): self.assertEqual(money(105), "$1.05")
    def test_money_deficit(self): self.assertEqual(money(-5), "-$0.05")
    def test_cli_multiple_expenses(self):
        r = subprocess.run([sys.executable,str(ROOT/"budget.py"),"10000","1200","2300"],capture_output=True,text=True)
        self.assertEqual(r.returncode,0); self.assertIn("Remaining: $65.00",r.stdout)
    def test_cli_bad_input(self):
        r = subprocess.run([sys.executable,str(ROOT/"budget.py"),"not-money"],capture_output=True,text=True)
        self.assertEqual(r.returncode,2); self.assertNotIn("Traceback",r.stderr)
    def test_cli_missing_income(self):
        r = subprocess.run([sys.executable,str(ROOT/"budget.py")],capture_output=True,text=True)
        self.assertEqual(r.returncode,2)

if __name__ == "__main__": unittest.main()
