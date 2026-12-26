import subprocess
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    ("layer", "source", "rule"),
    [
        ("service", "token = os.getenv('TOKEN')", "environment-location"),
        ("config", "token = os.getenv('TOKEN')", None),
        ("unit", "time.sleep(1)", "no-test-sleep"),
        ("unit", "test_other()", "independent-tests"),
        ("unit", "@pytest.fixture\ndef user(): pass", "fixture-location"),
        ("fixtures", "@pytest.fixture\ndef user(): pass", None),
        ("repository", "def save(): pass", "repository-operation"),
        ("service", "def save(): pass", "service-action"),
        ("service", "def main(): pass", None),
        ("service", "def create_user() -> bool: return True", None),
        ("service", "def check_database() -> bool: return True", "boolean-check"),
        ("validation", "def read_trace(): pass", "validation-operation"),
        ("validation", "def parse_entries() -> Iterator[int]: yield 1", "iterator-name"),
        ("validation", "def iter_entries() -> Iterator[int]: yield 1", None),
        ("validation", "def should_retry() -> bool: return True", None),
        ("service", "lookup = {user.id: user for user in users}", "index-name"),
        ("service", "self.user_by_id = {user.id: user for user in users}", None),
        ("service", "values = [x for x in items]", "short-variable"),
        ("schemas", "def first[T](values: list[T]) -> T: return values[0]", None),
        ("service", "value = unknown  # pyright: ignore", "pyright-ignore"),
        ("repository", "async def list_users(): pass", None),
    ],
)
def test_naming_rules(layer: str, source: str, rule: str | None, tmp_path: Path) -> None:
    rules = Path(__file__).parents[2] / "index-name.yml"
    folder = tmp_path / ("tests" if layer in {"unit", "fixtures"} else "src") / layer
    folder.mkdir(parents=True)
    (folder / "example.py").write_text(source, encoding="utf-8")
    result = subprocess.run(
        ["ast-grep", "scan", "--rule", str(rules), str(folder)],
        capture_output=True,
        encoding="utf-8",
    )
    diagnostics = result.stdout + result.stderr
    if rule is None:
        assert result.returncode == 0, diagnostics
    else:
        assert result.returncode != 0
        assert rule in diagnostics, diagnostics
