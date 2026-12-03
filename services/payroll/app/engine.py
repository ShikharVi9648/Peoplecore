"""Deterministic payroll calculations. Inputs and outputs use Decimal only."""
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from typing import Mapping

CENT = Decimal("0.01")
ZERO = Decimal("0")


class PayrollInputError(ValueError):
    pass


def money(value: Decimal) -> Decimal:
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def amount(value: str | int | Decimal, field: str) -> Decimal:
    try:
        result = Decimal(str(value))
    except Exception as exc:
        raise PayrollInputError(f"{field} must be a decimal amount") from exc
    if not result.is_finite() or result < ZERO:
        raise PayrollInputError(f"{field} must be finite and non-negative")
    return result


@dataclass(frozen=True)
class PayrollInput:
    employee_id: str
    period: str
    base_pay: Decimal
    allowances: Mapping[str, Decimal]
    deductions: Mapping[str, Decimal]
    overtime_hours: Decimal = ZERO
    overtime_rate: Decimal = ZERO
    unpaid_leave_days: Decimal = ZERO
    working_days: Decimal = Decimal("22")


def calculate_payroll(data: PayrollInput) -> dict:
    if not data.employee_id.strip():
        raise PayrollInputError("employee_id is required")
    if not data.period.strip():
        raise PayrollInputError("period is required")
    base = amount(data.base_pay, "base_pay")
    allowances = {k: amount(v, f"allowances.{k}") for k, v in data.allowances.items()}
    deductions = {k: amount(v, f"deductions.{k}") for k, v in data.deductions.items()}
    overtime_hours = amount(data.overtime_hours, "overtime_hours")
    overtime_rate = amount(data.overtime_rate, "overtime_rate")
    leave_days = amount(data.unpaid_leave_days, "unpaid_leave_days")
    working_days = amount(data.working_days, "working_days")
    if working_days <= ZERO:
        raise PayrollInputError("working_days must be greater than zero")
    if leave_days > working_days:
        raise PayrollInputError("unpaid_leave_days cannot exceed working_days")

    allowance_total = sum(allowances.values(), ZERO)
    overtime_pay = overtime_hours * overtime_rate
    unpaid_leave = base / working_days * leave_days
    gross = base + allowance_total + overtime_pay
    deduction_total = sum(deductions.values(), ZERO) + unpaid_leave
    net = gross - deduction_total
    if net < ZERO:
        raise PayrollInputError("deductions exceed gross pay")
    return {
        "employee_id": data.employee_id,
        "period": data.period,
        "currency": "INR",
        "base_pay": money(base),
        "allowances": {k: money(v) for k, v in allowances.items()},
        "allowance_total": money(allowance_total),
        "overtime_pay": money(overtime_pay),
        "gross_pay": money(gross),
        "unpaid_leave_deduction": money(unpaid_leave),
        "deductions": {k: money(v) for k, v in deductions.items()},
        "deduction_total": money(deduction_total),
        "net_pay": money(net),
        "rounding": "ROUND_HALF_UP to INR paise (0.01)",
    }
