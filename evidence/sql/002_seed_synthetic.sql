INSERT INTO departments(name,code) VALUES ('People Operations','PEOPLE'),('Engineering','ENG') ON CONFLICT DO NOTHING;
INSERT INTO employees(employee_number,email,first_name,last_name,department_id,hire_date,timezone)
SELECT 'PC-0001','ava.rao@example.test','Ava','Rao',id,'2024-04-01','Asia/Kolkata' FROM departments WHERE code='PEOPLE'
ON CONFLICT DO NOTHING;
INSERT INTO employees(employee_number,email,first_name,last_name,department_id,manager_id,hire_date,timezone)
SELECT 'PC-0002','noah.shah@example.test','Noah','Shah',d.id,m.id,'2025-01-15','Asia/Kolkata'
FROM departments d JOIN employees m ON m.employee_number='PC-0001' WHERE d.code='ENG'
ON CONFLICT DO NOTHING;
