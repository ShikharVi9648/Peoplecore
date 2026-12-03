from datetime import date

def calculate_headcount(as_of: date, employees: list[dict]) -> dict:
    active = [e for e in employees if e['hire_date'] <= as_of and
              (e.get('termination_date') is None or e['termination_date'] > as_of)]
    by_department: dict[str, int] = {}
    for employee in active:
        department = employee['department']
        by_department[department] = by_department.get(department, 0) + 1
    return {"as_of": as_of, "headcount": len(active), "by_department": by_department,
            "definition": "Hired on or before date and not terminated on or before date."}
