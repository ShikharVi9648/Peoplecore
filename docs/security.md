# Security notes

- Use synthetic records only. Never place credentials in source control; `.env` is ignored and `.env.example` contains placeholders.
- Salary and document access require server-side role plus resource checks before any production use. This is not yet implemented.
- Store timestamps in UTC, apply employee timezone for schedule display, and write audit records for sensitive mutations.
- Use short-lived access credentials, refresh rotation/revocation, secure cookies or equivalent, and deny-by-default policies before deployment.
- Redact payroll and personal data from structured logs. Current API logs only request metadata and stringified unexpected errors; review before production.
- Never send bank instructions. Payroll export remains mock/local-only.
