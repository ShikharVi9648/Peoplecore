# PeopleCore data model

```mermaid
erDiagram
 DEPARTMENTS ||--o{ EMPLOYEES : contains
 EMPLOYEES o|--o{ EMPLOYEES : manages
 EMPLOYEES ||--o| APP_USERS : authenticates
 EMPLOYEES ||--o{ SALARY_COMPONENTS : earns
 EMPLOYEES ||--o{ ATTENDANCE_EVENTS : records
 EMPLOYEES ||--o{ LEAVE_REQUESTS : requests
 EMPLOYEES ||--o{ LEAVE_BALANCES : owns
 APP_USERS ||--o{ PAYROLL_PERIODS : creates
 PAYROLL_PERIODS ||--o{ PAYSLIPS : includes
 EMPLOYEES ||--o{ PAYSLIPS : receives
 EMPLOYEES ||--o{ PERFORMANCE_REVIEWS : reviewed
 EMPLOYEES ||--o{ PERFORMANCE_REVIEWS : reviews
 EMPLOYEES ||--o{ EMPLOYEE_DOCUMENTS : has
 APP_USERS ||--o{ EMPLOYEE_DOCUMENTS : uploads
 APP_USERS o|--o{ AUDIT_LOGS : acts
 EMPLOYEES ||--o{ ONBOARDING_TASKS : completes
```

`PAYSLIPS` are unique by payroll period and employee. Leave request and attendance idempotency keys are unique. `INTEGRATION_JOBS` are idempotent by key and retried by the worker. This diagram describes the current schema; shifts are not yet assigned directly to employees or attendance events in the data model, so that relation is a planned boundary rather than an implemented foreign key.
