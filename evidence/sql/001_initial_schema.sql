CREATE EXTENSION IF NOT EXISTS pgcrypto;
CREATE TYPE user_role AS ENUM ('employee','manager','hr_officer','payroll_specialist','administrator');
CREATE TYPE leave_status AS ENUM ('pending','approved','rejected','cancelled');
CREATE TYPE payroll_status AS ENUM ('draft','calculating','approved','finalized','failed');
CREATE TABLE departments (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), name text NOT NULL UNIQUE, code text NOT NULL UNIQUE,
 created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE employees (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), employee_number text NOT NULL UNIQUE,
 email text NOT NULL UNIQUE, first_name text NOT NULL, last_name text NOT NULL,
 department_id uuid REFERENCES departments(id), manager_id uuid REFERENCES employees(id),
 hire_date date NOT NULL, termination_date date, timezone text NOT NULL DEFAULT 'UTC',
 active boolean NOT NULL DEFAULT true, created_at timestamptz NOT NULL DEFAULT now(),
 CHECK (termination_date IS NULL OR termination_date >= hire_date), CHECK (manager_id IS NULL OR manager_id <> id)
);
CREATE INDEX employees_department_idx ON employees(department_id);
CREATE INDEX employees_manager_idx ON employees(manager_id);
CREATE TABLE app_users (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), employee_id uuid UNIQUE REFERENCES employees(id),
 email text NOT NULL UNIQUE, password_hash text NOT NULL, role user_role NOT NULL,
 disabled_at timestamptz, created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE salary_components (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), employee_id uuid NOT NULL REFERENCES employees(id),
 component_name text NOT NULL, amount numeric(14,2) NOT NULL CHECK (amount >= 0),
 effective_from date NOT NULL, effective_to date, is_recurring boolean NOT NULL DEFAULT true,
 CHECK (effective_to IS NULL OR effective_to >= effective_from)
);
CREATE INDEX salary_employee_effective_idx ON salary_components(employee_id,effective_from,effective_to);
CREATE TABLE shifts (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), name text NOT NULL,
 local_start time NOT NULL, local_end time NOT NULL, timezone text NOT NULL,
 CHECK (local_start <> local_end)
);
CREATE TABLE attendance_events (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), employee_id uuid NOT NULL REFERENCES employees(id),
 event_key text NOT NULL UNIQUE, event_type text NOT NULL CHECK (event_type IN ('clock_in','clock_out','correction')),
 occurred_at timestamptz NOT NULL, source text NOT NULL, correction_reason text,
 created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX attendance_employee_time_idx ON attendance_events(employee_id,occurred_at);
CREATE TABLE leave_balances (
 employee_id uuid NOT NULL REFERENCES employees(id), leave_type text NOT NULL,
 balance_days numeric(7,2) NOT NULL CHECK (balance_days >= 0), updated_at timestamptz NOT NULL DEFAULT now(),
 PRIMARY KEY(employee_id,leave_type)
);
CREATE TABLE leave_requests (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), employee_id uuid NOT NULL REFERENCES employees(id),
 leave_type text NOT NULL, start_date date NOT NULL, end_date date NOT NULL,
 status leave_status NOT NULL DEFAULT 'pending', reason text NOT NULL,
 approved_by uuid REFERENCES employees(id), decided_at timestamptz, idempotency_key text NOT NULL UNIQUE,
 created_at timestamptz NOT NULL DEFAULT now(), CHECK (end_date >= start_date)
);
CREATE INDEX leave_employee_dates_idx ON leave_requests(employee_id,start_date,end_date);
CREATE TABLE payroll_periods (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), period_key text NOT NULL UNIQUE,
 start_date date NOT NULL, end_date date NOT NULL, status payroll_status NOT NULL DEFAULT 'draft',
 idempotency_key text NOT NULL UNIQUE, rules_version text NOT NULL,
 created_by uuid REFERENCES app_users(id), created_at timestamptz NOT NULL DEFAULT now(), finalized_at timestamptz,
 CHECK (end_date >= start_date)
);
CREATE TABLE payslips (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), period_id uuid NOT NULL REFERENCES payroll_periods(id),
 employee_id uuid NOT NULL REFERENCES employees(id), base_pay numeric(14,2) NOT NULL CHECK (base_pay >= 0),
 gross_pay numeric(14,2) NOT NULL CHECK (gross_pay >= 0), total_deductions numeric(14,2) NOT NULL CHECK (total_deductions >= 0),
 net_pay numeric(14,2) NOT NULL CHECK (net_pay >= 0), calculation jsonb NOT NULL,
 UNIQUE(period_id,employee_id)
);
CREATE TABLE performance_reviews (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), employee_id uuid NOT NULL REFERENCES employees(id),
 reviewer_id uuid NOT NULL REFERENCES employees(id), period text NOT NULL, score numeric(3,1) CHECK(score BETWEEN 1 AND 5),
 comments text NOT NULL DEFAULT '', created_at timestamptz NOT NULL DEFAULT now(), UNIQUE(employee_id,reviewer_id,period)
);
CREATE TABLE employee_documents (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), employee_id uuid NOT NULL REFERENCES employees(id),
 storage_key text NOT NULL UNIQUE, document_type text NOT NULL, uploaded_by uuid NOT NULL REFERENCES app_users(id),
 created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE audit_logs (
 id bigserial PRIMARY KEY, actor_user_id uuid REFERENCES app_users(id), action text NOT NULL,
 entity_type text NOT NULL, entity_id text NOT NULL, request_id text NOT NULL,
 metadata jsonb NOT NULL DEFAULT '{}', created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX audit_entity_idx ON audit_logs(entity_type,entity_id,created_at DESC);
