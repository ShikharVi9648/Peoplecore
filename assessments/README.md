# Assessment tracker

The working local platform now supports a subset of assessment workflows. A status of **partial** means some executable evidence exists; it does not mean the assignment meets every acceptance criterion. Do not submit an item as complete until its missing evidence below is produced.

| # | Assessment | Status | Implemented evidence | Remaining acceptance work |
|---|---|---|---|---|
| 01 | HRMS frontend | Partial | Profile, directory/create employee, attendance, leave request/approval, payslips/payroll run, reviews, documents metadata, onboarding checklist screens | Full design polish/accessibility audit, performance review UI polish, real file handling, broad browser tests, screenshots/demo |
| 02 | HRMS backend APIs | Partial | Versioned employee, department, attendance, shifts, leave, payroll, payslip, review, document metadata, integration, health APIs | Complete filtering/pagination, full resource matrix, API failure tests, remaining lifecycle/workflow cases |
| 03 | HR database model | Partial | PostgreSQL tables, constraints, indexes, three incremental SQL scripts, synthetic seed and payroll/leave uniqueness | Migration runner/version table, ER diagram, rollback/concurrency validation, query plan evidence |
| 04 | HR data security | Partial | JWT verification, role gates, direct-report checks, employee self-scope, protected salary routes, audit records, signed webhook | Real login/password/refresh/revocation, document authorization provider, threat-model evidence, full security test suite |
| 05 | Python payroll engine | Partial | Decimal calculations, configurable components, rounding, FastAPI endpoint, payroll run lock/replay behavior | Benchmark artifact, tax/config rules review, broader API/transaction regression tests |
| 06 | FastAPI workforce analytics | Partial | Headcount, hiring/attrition, attendance and leave formulas, Pydantic validation, tests | API contract coverage and benchmark/report evidence for all required sample windows |
| 07 | Attendance and leave engine | Partial | Idempotent clock events, timezone-aware overnight helper, overlap rejection, transactional leave decisions/balance update, correction API | Holiday-aware working-day calculation, shift assignment pipeline, DST boundary tests, race/concurrency tests |
| 08 | HR third-party integrations | Partial | Idempotent mock email/calendar/storage job adapter, HMAC webhook, mock payroll CSV | Real sandbox provider adapters, timeout/retry policy and failure/recovery evidence; no bank instructions |
| 09 | Docker HRMS stack | Partial | Web/API/payroll/analytics/PostgreSQL/Redis Compose stack, healthchecks, non-root service images | Scheduled worker, resource limits and full failure/restart evidence |
| 10 | Git and payroll code governance | Partial | PR template, CODEOWNERS template, migration/payroll review notes | Replace reviewer placeholder and enable protected branches/rules in your GitHub account |
| 11 | HRMS CI/CD | Partial | GitHub Actions run unit tests, dependency audit, container builds and smoke test | Configure GitHub environment approval and deploy secrets/host; capture successful deployment run |
| 12 | Payroll and HR testing | Partial | 16 automated unit/render tests plus live role, leave approval, payroll replay and service smoke checks | Automated DB/API/browser/security suites and required edge-case coverage report |
| 13 | HRMS API documentation | Partial | OpenAPI draft and Postman collection for representative routes | Document every route, schemas, auth matrix, validation/errors, examples; validate collection end-to-end |
| 14 | Secure HRMS deployment | Pending | Secret placeholders and deployment guidance | HTTPS host, private database, managed secrets, encrypted backup/restore proof, retention and monitoring evidence |
| 15 | HRMS incident simulation | Partial | Payroll idempotency/replay path and incident runbook | Execute all five scenarios, save root-cause evidence, fixes and regression results |

## External account steps

Live deployment, protected GitHub branch settings, reviewers, DNS/HTTPS, secret storage, and backup retention require configuration in accounts and infrastructure you control. No live payroll or bank provider is configured.
