# Express API

Versioned API shell with request IDs, Helmet, constrained CORS, JSON limits, safe error responses, and a timeout-bounded payroll preview proxy. Start with `npm install` then `npm run dev` from this workspace. API docs will be published from `../../docs/openapi.yaml` when the documentation service is connected.

**Not ready for real HR data:** JWT/session authentication, full RBAC/resource authorization, database repositories, audit writes, and most business modules remain unimplemented. Do not expose this API publicly until these controls are completed.
