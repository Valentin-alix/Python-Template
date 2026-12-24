---
name: clean-code
description: Audit a diff, file, directory or pull request for code quality and redundant tests. Report findings and recommend simplifications.
---

# Clean code audit

1. Use the requested scope. By default, inspect `git diff HEAD` and untracked files from
   `git ls-files --others --exclude-standard`. Respect the exploration limits in the root
   `AGENTS.md`. If the default scope is empty, ask what to audit.
2. For Python changes, run `uv run vulture <paths> --min-confidence 80` on the relevant
   files or modules. For a repository-wide audit, use `uv run poe dead_code`.
   Confirm candidates with repository searches and check dynamic dispatch and framework hooks before reporting dead code.
4. Review each test in scope. Name each test recommended for deletion and explain why
   removing it would preserve meaningful coverage. If tests were reviewed and none
   qualify, say so briefly.
5. Group findings by category, prioritizing impact and confidence. Include the file,
   line, problem and proposed fix for each finding.
6. Report findings before editing and wait for approval unless the user already requested
   fixes. After applying fixes, follow the validation instructions in the root `AGENTS.md`.
