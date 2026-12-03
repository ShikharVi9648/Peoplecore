CREATE UNIQUE INDEX IF NOT EXISTS salary_components_employee_component_effective_uq
  ON salary_components(employee_id,component_name,effective_from);
INSERT INTO salary_components(employee_id,component_name,amount,effective_from)
SELECT id,'base_salary',50000,'2026-01-01' FROM employees e WHERE employee_number='PC-0001'
ON CONFLICT(employee_id,component_name,effective_from) DO NOTHING;
INSERT INTO salary_components(employee_id,component_name,amount,effective_from)
SELECT id,'base_salary',42000,'2026-01-01' FROM employees e WHERE employee_number='PC-0002'
ON CONFLICT(employee_id,component_name,effective_from) DO NOTHING;
INSERT INTO leave_balances(employee_id,leave_type,balance_days)
SELECT id,'annual',18 FROM employees WHERE employee_number IN ('PC-0001','PC-0002')
ON CONFLICT(employee_id,leave_type) DO NOTHING;
INSERT INTO leave_balances(employee_id,leave_type,balance_days)
SELECT id,'sick',8 FROM employees WHERE employee_number IN ('PC-0001','PC-0002')
ON CONFLICT(employee_id,leave_type) DO NOTHING;
