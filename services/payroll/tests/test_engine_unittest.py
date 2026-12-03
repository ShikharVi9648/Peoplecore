"""Dependency-free regression checks: python -m unittest discover -s tests."""
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from decimal import Decimal
from app.engine import PayrollInput, PayrollInputError, calculate_payroll

class PayrollEngineTests(unittest.TestCase):
    def test_calculation_and_rounding(self):
        result = calculate_payroll(PayrollInput('EMP-001','2026-12',Decimal('50000'),{'housing':Decimal('5000')},{'tax':Decimal('2500')},Decimal('2'),Decimal('500'),Decimal('1'),Decimal('22')))
        self.assertEqual(result['gross_pay'], Decimal('56000.00'))
        self.assertEqual(result['unpaid_leave_deduction'], Decimal('2272.73'))
        self.assertEqual(result['net_pay'], Decimal('51227.27'))
    def test_invalid_leave_is_rejected(self):
        with self.assertRaisesRegex(PayrollInputError, 'cannot exceed'):
            calculate_payroll(PayrollInput('EMP-001','2026-12',Decimal('100'),{},{},unpaid_leave_days=Decimal('23')))
    def test_negative_amount_is_rejected(self):
        with self.assertRaisesRegex(PayrollInputError, 'non-negative'):
            calculate_payroll(PayrollInput('EMP-001','2026-12',Decimal('-1'),{},{}))
    def test_excess_deduction_is_rejected(self):
        with self.assertRaisesRegex(PayrollInputError, 'exceed gross'):
            calculate_payroll(PayrollInput('EMP-001','2026-12',Decimal('100'),{},{'advance':Decimal('101')}))

if __name__ == '__main__': unittest.main()
