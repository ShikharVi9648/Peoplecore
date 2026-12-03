# Push to your GitHub repository

This local repository is initialized on branch `main`. No remote is configured, and no files have been pushed.

1. Set your author identity if Git has not already been configured: `git config --global user.name "Your Name"` and `git config --global user.email "your-email@example.com"`.
2. Review changes with `git status` and `git diff --stat`.
3. Create meaningful commits by assessment area, for example: `git add services/payroll assessments/A05-python-payroll-engine.md && git commit -m "feat(payroll): add Decimal payroll calculator"`.
4. Create an empty repository in your GitHub account.
5. Add it as the remote and push: `git remote add origin <your-repository-url>` then `git push -u origin main`.
6. In GitHub settings, enable pull requests, require CI, add a real payroll reviewer, and protect `main`. `@github-handle` in CODEOWNERS is a placeholder and must be replaced.

Do not commit `.env`, credentials, or real employee information. `.env.example` is safe placeholder configuration only.
