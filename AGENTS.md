# Python Base Harness

Python 3.15.2. Keep application code in `src/`, tooling in `scripts/` and tests in `tests/`.

## Validation

Run commands from the repository root:

- `uv run poe verify` applies Ruff fixes and formatting, checks naming, complexity, imports and types, then runs affected tests with pytest-testmon.
- `uv run poe check_naming` uses ast-grep to flag single-letter bindings, Pyright suppressions and incorrectly named direct indexes such as `{user.id: user for user in users}` assigned to variables or `self` attributes.
- `uv run poe verify_full` runs all checks and the full test suite on four pytest workers. It includes Vulture and jscpd (Node.js required). Run it after changing index-name.yml because testmon tracks Python dependencies. CI runs it on Windows and Linux.
- `uv run poe coverage` measures line and branch coverage on demand.
- Ruff enforces a maximum cyclomatic complexity of 15, 15 branches and 60 statements per function.

## Simplicity

- Choose the simplest implementation that meets current requirements. Avoid speculative abstractions, configuration flags and single-use wrappers that merely forward calls.
- Reuse existing logic before adding functions or classes.
- Remove imports, parameters, dependencies and compatibility layers made obsolete by your changes. Add backward compatibility only when explicitly required. Remove obsolete formats and migration code. Never delete user data without explicit approval.
- Trust established internal invariants. Avoid redundant checks and exception handlers for impossible cases. Never silently swallow errors.

## Architecture

- Use absolute imports. Read application environment variables in src/config.py or src/config/. End exception names with Error.
- Keep application modules independent of scripts and tests. Avoid cycles between sibling modules.
- Separate calculations from presentation and I/O.
- Maintain import contracts in `pyproject.toml`. Check new packages have an `__init__.py` so Grimp discovers them. Run the Poe task from the repository root with `uv run poe check_imports`.

- Keep responsibilities in the appropriate modules and layers. Keep constructors focused on initialization.
- Avoid blocking operations in async functions and signal handlers.

## Naming and typing

- In service/, name actions with a verb and subject. In validation/, use validate_ for payload checks and parse_ for decoding. Prefix iterator producers with iter_ and boolean checks with is_, has_, can_ or should_. Actions returning a success flag keep their business verb.
- In repository/, name public operations get_, list_, exists_, count_, insert_, update_ or delete_ followed by their subject.
- Name lookup dictionaries `value_by_key`, e.g. `user_by_account_id` or `users_by_server_id` for groups. Use `price_by_server_id_and_item_id` for tuple keys and `price_by_item_id_by_server_id[server_id][item_id]` for nested indexes. Name records, payloads, headers, metadata and keyword arguments by purpose.
- Use plural nouns for collections, including irregular plurals such as `children`.
- Phrase boolean states as predicates such as `is_connected`, `has_items` or `can_move`. Use action names such as `skip_cache` for options.
- Include units in numeric durations, e.g. `timeout_seconds`, `delay_ms` or `duration_turns`. Preserve external API and serialized field names.

- Use descriptive names for variables and parameters. Single-character names are forbidden even in loops, comprehensions, generator expressions, and lambdas. The exceptions are `_` and generic type parameters, including `TypeVar`, `ParamSpec`, `TypeVarTuple`, `Generic[T]`, and declarations such as `class Box[T]` or `def first[T](...)`.
- Don't use `TYPE_CHECKING`. Resolve circular imports at the source by restructuring dependencies or moving shared types into an independent module.
- Validate and type external input at boundaries; reuse existing schema models. Avoid speculative fallbacks and `# pyright: ignore`.

## Documentation

- Update documentation when a change makes it inaccurate.
- Keep project-specific goals, plans and experiment results under `docs/projects/<project>/`.
- Use concise comments when they explain a non-obvious decision or constraint. Avoid restating the code.
- Use docstrings only for non-obvious contracts or constraints. Keep documentation concise and remove information made obsolete by your changes.

## Tests

- Keep offline unit tests in tests/unit/, external services and database tests in tests/integration/ and tooling checks in tests/checks/. Unit tests block network sockets.
- Keep suites independent. Share helpers and JSON or JSONL data in tests/fixtures/. Define fixtures there or in a suite conftest.py. Avoid sleeps and calls between tests. Name modules test_*.py. Run uv run poe check_fixtures to verify placement.
- Reproduce the issue or establish current behavior before making a change. Verify the change before adding or updating regression tests.
- Each test must protect a distinct observable behavior or meaningful regression. Avoid tests that merely repeat schema definitions, constants, tuning values, mock returns, implementation details or existing coverage.
- Remove redundant or obsolete tests within the scope of your changes.

## Before finishing

- Review your diff, including new files, for unnecessary complexity, duplication, dead code, redundant tests and unrelated changes.
- Simplify your changes before final validation. Keep cleanup scoped to the task.
