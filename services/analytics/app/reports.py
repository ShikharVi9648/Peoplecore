from collections import Counter
from datetime import date

def workforce_report(as_of: date, employees: list[dict], attendance: list[dict], leave: list[dict]) -> dict:
    active=[e for e in employees if e['hire_date']<=as_of and (e.get('termination_date') is None or e['termination_date']>as_of)]
    depts=Counter(e['department'] for e in active)
    hired=Counter(e['hire_date'].strftime('%Y-%m') for e in employees if e['hire_date'].year==as_of.year)
    exits=Counter(e['termination_date'].strftime('%Y-%m') for e in employees if e.get('termination_date') and e['termination_date'].year==as_of.year)
    scheduled=sum(max(0,int(a['scheduled_days'])) for a in attendance)
    present=sum(max(0,min(int(a['present_days']),int(a['scheduled_days']))) for a in attendance)
    entitled=sum(max(0,float(x['entitled_days'])) for x in leave)
    taken=sum(max(0,min(float(x['taken_days']),float(x['entitled_days']))) for x in leave)
    return {
      'as_of':as_of,'headcount':len(active),'by_department':dict(depts),
      'hiring_by_month':dict(sorted(hired.items())),'attrition_by_month':dict(sorted(exits.items())),
      'attendance_rate':round(present/scheduled,4) if scheduled else None,
      'leave_utilization':round(taken/entitled,4) if entitled else None,
      'definitions':{'headcount':'Hired by as_of and not terminated by as_of.','attendance_rate':'Sum of present scheduled days divided by scheduled days.','leave_utilization':'Leave taken divided by leave entitled; each input capped at entitlement.'}
    }
