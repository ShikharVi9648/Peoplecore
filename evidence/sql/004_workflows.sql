CREATE TABLE IF NOT EXISTS holidays (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), name text NOT NULL,
 holiday_date date NOT NULL, region text NOT NULL DEFAULT 'global', UNIQUE(holiday_date,region)
);
CREATE TABLE IF NOT EXISTS onboarding_tasks (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), employee_id uuid NOT NULL REFERENCES employees(id),
 task_key text NOT NULL, title text NOT NULL, status text NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','completed','blocked')),
 due_date date, completed_at timestamptz, UNIQUE(employee_id,task_key)
);
CREATE TABLE IF NOT EXISTS integration_jobs (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), provider text NOT NULL CHECK(provider IN ('mock_email','mock_calendar','mock_storage')),
 idempotency_key text NOT NULL UNIQUE, payload jsonb NOT NULL, status text NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','delivered','failed')),
 attempts integer NOT NULL DEFAULT 0, last_error text, created_at timestamptz NOT NULL DEFAULT now(), delivered_at timestamptz
);
ALTER TABLE integration_jobs ADD COLUMN IF NOT EXISTS next_attempt_at timestamptz NOT NULL DEFAULT now();
CREATE INDEX IF NOT EXISTS integration_jobs_status_created_idx ON integration_jobs(status,next_attempt_at,created_at);
INSERT INTO holidays(name,holiday_date,region) VALUES ('New Year','2026-01-01','global') ON CONFLICT DO NOTHING;
INSERT INTO onboarding_tasks(employee_id,task_key,title)
SELECT e.id,v.task_key,v.title FROM employees e CROSS JOIN (VALUES
 ('profile','Complete personal profile'),('documents','Submit required documents'),
 ('policy','Review employee policies'),('equipment','Confirm equipment setup')
) AS v(task_key,title)
ON CONFLICT(employee_id,task_key) DO NOTHING;
