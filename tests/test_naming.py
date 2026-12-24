import subprocess
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    ("source", "rule"),
    [
        ("lookup = {user.id: user for user in users}", "index-name"),
        ("self.user_by_id = {user.id: user for user in users}", None),
        ("values = [x for x in items]", "short-variable"),
        ("def first[T](values: list[T]) -> T: return values[0]", None),
        ("value = unknown  # pyright: ignore", "pyright-ignore"),
    ],
)
def test_naming_rules(source: str, rule: str | None) -> None:
    rules = Path(__file__).parents[1] / "index-name.yml"
    result = subprocess.run(
        ["ast-grep", "scan", "--stdin", "--rule", str(rules)],
        input=source,
        capture_output=True,
        encoding="utf-8",
    )
    diagnostics = result.stdout + result.stderr
    if rule is None:
        assert result.returncode == 0, diagnostics
    else:
        assert result.returncode != 0
        assert rule in diagnostics, diagnostics
