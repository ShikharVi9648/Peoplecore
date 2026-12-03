import { z } from 'zod';

export const payrollSchema = z.object({
  employee_id: z.string().min(1).max(64),
  period: z.string().regex(/^\d{4}-(0[1-9]|1[0-2])$/),
  base_pay: z.number().nonnegative(),
  allowances: z.record(z.string(), z.number().nonnegative()).default({}),
  deductions: z.record(z.string(), z.number().nonnegative()).default({}),
  overtime_hours: z.number().nonnegative().default(0),
  overtime_rate: z.number().nonnegative().default(0),
  unpaid_leave_days: z.number().nonnegative().default(0),
  working_days: z.number().positive().default(22)
});

export function validatePayrollPreview(input: unknown) {
  const result = payrollSchema.safeParse(input);
  if (!result.success) return { success: false as const, issues: result.error.issues };
  if (result.data.unpaid_leave_days > result.data.working_days) {
    return { success: false as const, businessError: 'Unpaid leave days exceed working days.' };
  }
  return { success: true as const, data: result.data };
}
