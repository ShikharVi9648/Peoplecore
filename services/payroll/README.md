# Payroll service

FastAPI adapter around a deterministic calculation engine. All monetary arithmetic uses `Decimal`; final amounts round half-up to INR paise. Unpaid leave is prorated against configured working days and base pay. This is an educational rule set, not legal/tax advice.

Run `python -m pip install -r requirements.txt`, then `uvicorn app.main:app --reload --port 8001`. Tests: `python -m unittest discover -s tests -p '*unittest.py'` (dependency-free), plus `pytest -q` when the development dependencies are installed. API docs: `/docs`. Calculation endpoint: `POST /v1/payroll/calculate`.

Current limitation: calculations are pure and deterministic, but persisted payroll runs, database transactions, and request idempotency are not wired yet.
