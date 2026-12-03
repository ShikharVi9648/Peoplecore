import sys, unittest
from datetime import date
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from app.reports import workforce_report
class ReportTests(unittest.TestCase):
 def test_counts_trends_attendance_and_leave(self):
  result=workforce_report(date(2026,12,1),[
   {'employee_id':'a','hire_date':date(2024,1,1),'termination_date':None,'department':'Eng'},
   {'employee_id':'b','hire_date':date(2026,3,1),'termination_date':None,'department':'People'},
   {'employee_id':'c','hire_date':date(2021,1,1),'termination_date':date(2026,8,1),'department':'Eng'}],
   [{'employee_id':'a','scheduled_days':20,'present_days':18}],
   [{'employee_id':'a','entitled_days':20,'taken_days':5}])
  self.assertEqual(result['headcount'],2);self.assertEqual(result['hiring_by_month']['2026-03'],1)
  self.assertEqual(result['attrition_by_month']['2026-08'],1);self.assertEqual(result['attendance_rate'],0.9);self.assertEqual(result['leave_utilization'],0.25)
 def test_empty_denominators_are_unknown_not_zero(self):
  r=workforce_report(date(2026,1,1),[],[],[]);self.assertIsNone(r['attendance_rate']);self.assertIsNone(r['leave_utilization'])
if __name__=='__main__':unittest.main()
