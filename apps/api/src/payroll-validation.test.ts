import { describe, expect, it } from 'vitest';
import { validatePayrollPreview } from './payroll-validation.js';

const valid = { employee_id: 'PC-1', period: '2026-12', base_pay: 50000 };
describe('payroll preview validation', () => {
  it('accepts valid input and applies explicit defaults', () => {
    const result = validatePayrollPreview(valid);
    expect(result.success).toBe(true);
    if (result.success) expect(result.data.working_days).toBe(22);
  });
  it('rejects invalid period and negative pay', () => {
    expect(validatePayrollPreview({ ...valid, period: 'December', base_pay: -1 }).success).toBe(false);
  });
  it('rejects unpaid leave above working days', () => {
    const result = validatePayrollPreview({ ...valid, unpaid_leave_days: 23, working_days: 22 });
    expect(result.success).toBe(false);
  });
});
