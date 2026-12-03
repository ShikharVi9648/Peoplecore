from decimal import Decimal
import pytest
from app.engine import PayrollInput, PayrollInputError, calculate_payroll


def test_calculates_pay_with_half_up_rounding():
    result = calculate_payroll(PayrollInput(
        employee_id="EMP-001", period="2026-12", base_pay=Decimal("50000"),
        allowances={"housing": Decimal("5000")}, deductions={"tax": Decimal("2500")},
        overtime_hours=Decimal("2"), overtime_rate=Decimal("500"),
        unpaid_leave_days=Decimal("1"), working_days=Decimal("22")))
    assert result["gross_pay"] == Decimal("56000.00")
    assert result["unpaid_leave_deduction"] == Decimal("2272.73")
    assert result["net_pay"] == Decimal("51227.27")


def test_rejects_leave_above_working_days():
    with pytest.raises(PayrollInputError, match="cannot exceed"):
        calculate_payroll(PayrollInput("EMP-1", "2026-12", Decimal("100"), {}, {},
                                      unpaid_leave_days=Decimal("23")))


def test_rejects_negative_values():
    with pytest.raises(PayrollInputError, match="non-negative"):
        calculate_payroll(PayrollInput("EMP-1", "2026-12", Decimal("-1"), {}, {}))


def test_rejects_deductions_above_gross():
    with pytest.raises(PayrollInputError, match="exceed gross"):
        calculate_payroll(PayrollInput("EMP-1", "2026-12", Decimal("100"), {}, {"advance": Decimal("101")}))
