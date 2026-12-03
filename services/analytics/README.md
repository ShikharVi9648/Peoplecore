# Workforce analytics

FastAPI service with synthetic-data headcount calculation. The service includes a time-zone-aware overnight shift interval helper and date overlap rules. Attrition, hiring, attendance aggregation, leave-utilization endpoints, and approval transactions are not implemented yet. Headcount counts employees active at the given date; termination is effective at the start of the termination date.

Install requirements and run `uvicorn app.main:app --reload --port 8002`. OpenAPI docs are at `/docs`.
