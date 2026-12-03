from datetime import date
from fastapi import FastAPI
from pydantic import BaseModel, Field
from .workforce import calculate_headcount

app = FastAPI(title="PeopleCore Workforce Analytics", version="1.0.0")

class Employee(BaseModel):
    employee_id: str = Field(min_length=1)
    hire_date: date
    termination_date: date | None = None
    department: str = Field(min_length=1)

class WorkforceSnapshot(BaseModel):
    as_of: date
    employees: list[Employee]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/v1/analytics/headcount")
def headcount(snapshot: WorkforceSnapshot):
    return calculate_headcount(snapshot.as_of, [employee.model_dump() for employee in snapshot.employees])

class AttendanceSummary(BaseModel):
    employee_id: str = Field(min_length=1)
    scheduled_days: int = Field(ge=0, le=366)
    present_days: int = Field(ge=0, le=366)

class LeaveSummary(BaseModel):
    employee_id: str = Field(min_length=1)
    entitled_days: float = Field(ge=0, le=366)
    taken_days: float = Field(ge=0, le=366)

class WorkforceReportRequest(BaseModel):
    as_of: date
    employees: list[Employee]
    attendance: list[AttendanceSummary] = []
    leave: list[LeaveSummary] = []

@app.post('/v1/analytics/workforce')
def workforce_report_api(request: WorkforceReportRequest):
    from .reports import workforce_report
    return workforce_report(request.as_of,[x.model_dump() for x in request.employees],[x.model_dump() for x in request.attendance],[x.model_dump() for x in request.leave])
