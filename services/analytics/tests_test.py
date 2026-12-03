"""Pure analytics boundary logic checks run after FastAPI dependencies are installed."""
from datetime import date
from app.main import Employee, WorkforceSnapshot, headcount

def test_headcount_as_of_date():
    payload = WorkforceSnapshot(as_of=date(2026, 12, 1), employees=[
      Employee(employee_id='A',hire_date=date(2020,1,1),department='Eng'),
      Employee(employee_id='B',hire_date=date(2026,12,2),department='Eng'),
      Employee(employee_id='C',hire_date=date(2020,1,1),termination_date=date(2026,12,1),department='People')])
    result = headcount(payload)
    assert result['headcount'] == 1
    assert result['by_department'] == {'Eng': 1}
