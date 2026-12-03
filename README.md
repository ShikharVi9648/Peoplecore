# PeopleCore

PeopleCore is an educational HRMS monorepo built from the 15-assessment handbook. It uses synthetic employee data and development-only demo authentication. It is not a production payroll or compliance system.

## Run locally

Install Docker Desktop and start its engine. Copy `.env.example` to `.env`, replace the local secret placeholders, then run:

```sh
docker compose up --build -d
```

The default host ports avoid the conflicts found on the learner's Mac:

- Web: `http://localhost:3001`
- Express API: `http://localhost:4001`
- Payroll API docs: `http://localhost:8001/docs`
- Analytics API docs: `http://localhost:8002/docs`

For an older database volume, apply newly added migrations once; see [local testing guide](docs/testing.md). Demo sign-in is restricted to non-production and is not a production authentication system.

## Main workflows

The UI role selector supports synthetic employee, manager, HR, payroll specialist, and administrator demonstrations. It includes profile, onboarding checklist, directory/onboarding, attendance clock, leave requests/decisions, payslips/payroll execution, performance reviews, and restricted document metadata. The integration providers and payroll file export are explicitly mock-only.

## Repository map

- `apps/web`: Next.js/TypeScript user interface
- `apps/api`: Express REST API and authorization boundaries
- `services/payroll`: Decimal payroll calculation and FastAPI adapter
- `services/analytics`: workforce reports and time-zone helpers
- `evidence/sql`: PostgreSQL schema, seed data, and incremental migrations
- `assessments`: requirements and honest evidence tracker for all 15 assignments
- `docs`: architecture, ER diagram, security, API, operations, testing and deployment notes
- `.github/workflows`: test/build/smoke CI and manual deployment workflow

## Validate

```sh
node scripts/smoke.mjs
docker compose logs --tail=100
```

The Docker builds run the API, UI, payroll and analytics test suites before building their images. See [test guide](docs/testing.md) and [assessment tracker](assessments/README.md). A green build does not establish that all 15 assessment criteria are complete.

## GitHub

This folder is initialized on `main` without commits or a remote. Follow [GitHub setup](docs/github.md) to configure your author identity, make meaningful commits, add your own remote, and push. Enable branch protection and replace the reviewer placeholder.

## Safety

Use synthetic records only. Never commit `.env`, real employee data, credentials, identity documents or payroll data. The CSV export is not a payment instruction. Replace demo authentication and mock integrations before any non-local use.
