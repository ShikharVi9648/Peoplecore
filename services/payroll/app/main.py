from decimal import Decimal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .engine import PayrollInput, PayrollInputError, calculate_payroll

app = FastAPI(title="PeopleCore Payroll", version="1.0.0")

class PayrollRequest(BaseModel):
    employee_id: str = Field(min_length=1, max_length=64)
    period: str = Field(pattern=r"^\d{4}-(0[1-9]|1[0-2])$")
    base_pay: Decimal = Field(ge=0)
    allowances: dict[str, Decimal] = {}
    deductions: dict[str, Decimal] = {}
    overtime_hours: Decimal = Field(default=Decimal("0"), ge=0)
    overtime_rate: Decimal = Field(default=Decimal("0"), ge=0)
    unpaid_leave_days: Decimal = Field(default=Decimal("0"), ge=0)
    working_days: Decimal = Field(default=Decimal("22"), gt=0)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/v1/payroll/calculate")
def payroll(request: PayrollRequest):
    try:
        result = calculate_payroll(PayrollInput(**request.model_dump()))
        return result
    except PayrollInputError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
