# Local validation guide

## Start the stack

Docker Compose maps the UI to `http://localhost:3001` and API to `http://localhost:4001` by default, to avoid common local port conflicts. Override `WEB_HOST_PORT` or `API_HOST_PORT` in `.env` if either port is taken.

```sh
docker compose up --build -d
docker compose ps
```

If your database volume existed before `003_demo_defaults.sql` was added, apply it once:

```sh
docker compose exec -T db sh -lc 'psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB" -f /docker-entrypoint-initdb.d/003_demo_defaults.sql'
```

Open `http://localhost:3001`. The role selector switches among synthetic local demo roles. Employee demo maps to PC-0002 and manager to PC-0001 so the leave-approval path can be demonstrated. Demo authentication is disabled when `NODE_ENV=production`.

## Automated checks

Each image build runs its own checks:

- API: 3 validation tests and TypeScript compilation.
- Web: dashboard render test and Next.js production build.
- Payroll: dependency-free Decimal engine unit tests.
- Analytics: dependency-free attendance, headcount, and workforce report tests.

For a quick live check while the stack is running:

```sh
node scripts/smoke.mjs
```

For workflow demonstration: sign in as employee, clock in, submit leave; switch to manager and approve it; switch to payroll specialist and run the current month payroll, then inspect payslips and download the mock CSV at `/api/v1/payroll/export.csv?period=YYYY-MM` using a payroll-specialist bearer token.

Use only synthetic data. Payroll export is a local CSV, not a payment instruction.
