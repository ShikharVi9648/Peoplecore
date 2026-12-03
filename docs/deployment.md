# Secure deployment blueprint

`compose.production.yaml` removes public ports from the application and database services and places Nginx in front of the UI/API. Before use, provide a real DNS name, TLS certificate files under `TLS_CERT_DIR`, `PUBLIC_API_URL`, `PUBLIC_WEB_ORIGIN`, and production secrets through a secret manager or protected host environment. Do not use `.env.example` values in production. Demo login is disabled when `NODE_ENV=production`.

The deployment remains unverified until it is run on a host you control. The database volume must be backed up to encrypted off-host storage, and restore must be tested into an isolated database. `scripts/backup-encrypted.sh` requires `age` and a protected `BACKUP_AGE_RECIPIENT`/`BACKUP_DIR`; it does not establish retention or restore validation by itself.

GitHub Actions has a manually dispatched `production` environment workflow. Configure required reviewers and SSH secrets in GitHub before running it. No DNS, TLS certificate, cloud account, or deployment credential is included here.
