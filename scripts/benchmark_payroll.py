"""Simple correctness/performance benchmark: python scripts/benchmark_payroll.py"""
import sys
import time
from decimal import Decimal
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'services'/'payroll'))
from app.engine import PayrollInput,calculate_payroll

sample=PayrollInput('PC-0001','2026-12',Decimal('50000.00'),{'housing':Decimal('5000.00')},{'tax':Decimal('2500.00')},Decimal('2'),Decimal('500'),Decimal('1'),Decimal('22'))
expected=Decimal('51227.27')
start=time.perf_counter()
for _ in range(10000):
 result=calculate_payroll(sample)
elapsed=time.perf_counter()-start
assert result['net_pay']==expected
print(f'10,000 deterministic calculations passed in {elapsed:.4f}s ({10000/elapsed:.0f}/s); sample net_pay={result["net_pay"]}')
