import sys
import unittest
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from app.workforce import calculate_headcount

class WorkforceTests(unittest.TestCase):
    def test_headcount_date_boundary_and_department(self):
        result = calculate_headcount(date(2026,12,1), [
          {'employee_id':'A','hire_date':date(2020,1,1),'termination_date':None,'department':'Eng'},
          {'employee_id':'B','hire_date':date(2026,12,2),'termination_date':None,'department':'Eng'},
          {'employee_id':'C','hire_date':date(2020,1,1),'termination_date':date(2026,12,1),'department':'People'}])
        self.assertEqual(result['headcount'], 1)
        self.assertEqual(result['by_department'], {'Eng': 1})
    def test_empty_snapshot(self):
        self.assertEqual(calculate_headcount(date(2026,1,1),[])['headcount'],0)

if __name__ == '__main__': unittest.main()
