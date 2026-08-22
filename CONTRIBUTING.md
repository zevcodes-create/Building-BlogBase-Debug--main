# Contributing to BlogBase

Follow these steps exactly — this is the same flow used in real open-source projects.

1. **Fork** this repository to your own GitHub account.
2. **Clone** your fork:
   ```bash
   git clone https://github.com/<your-username>/blogbase.git
   cd blogbase
   ```
3. **Create a branch** named after the issue you're fixing:
   ```bash
   git checkout -b fix/issue-3-sql-injection
   ```
4. Make your changes. Test them locally by running the app.
5. **Commit** with a clear, conventional message:
   ```bash
   git add .
   git commit -m "fix: sanitize search query to prevent SQL injection (#3)"
   ```
6. **Push** to your fork:
   ```bash
   git push origin fix/issue-3-sql-injection
   ```
7. **Open a Pull Request** back to the original repo. Use the PR template.
   Reference the issue number, e.g. `Closes #3`.

## Commit message style

Use one of these prefixes: `fix:`, `feat:`, `perf:`, `docs:`, `style:`, `refactor:`, `test:`

Good: `fix: escape HTML in post body to prevent stored XSS (#4)`
Bad: `update stuff`

## Notes

- Don't fix issues you didn't pick — focus your PR on 1-3 related issues, not everything at once.
- Small, focused PRs are easier to review (and score higher) than one giant PR.
