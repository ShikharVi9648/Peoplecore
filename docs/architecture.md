# Architecture and ownership

```mermaid
flowchart LR
  Browser[Next.js UI] -->|HTTPS / JSON| API[Express API]
  API -->|SQL transactions| DB[(PostgreSQL system of record)]
  API -->|bounded HTTP call| Payroll[FastAPI payroll calculator]
  API -->|bounded HTTP call| Analytics[FastAPI workforce analytics]
  API --> Jobs[Redis / worker boundary]
  API --> Storage[Document storage adapter]
```

PostgreSQL owns employees, reporting lines, salary components, attendance/leave, payroll periods, payslips, reviews, documents metadata, users, and audit records. Python services receive validated request data and calculate/aggregate; they do not own canonical employee/payroll records. Redis is for queues/cache only, never the source of truth.

The diagram shows intended boundaries. The present code implements only the payroll calculation endpoint, headcount calculation, initial schema, Express preview proxy, and a clearly labeled frontend preview. Database persistence, auth, workers, analytics integration, and document provider are pending.

The current ER view is in [database-er.md](database-er.md). `apps/api` owns database access; the Python services receive calculation/report inputs and do not own canonical records. The Node worker claims retryable mock integration rows using `FOR UPDATE SKIP LOCKED`; provider effects remain mock-only.
