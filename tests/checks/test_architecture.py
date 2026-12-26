import shutil
import subprocess
from pathlib import Path


def test_suite_import_boundaries(tmp_path: Path) -> None:
    config = Path(__file__).parents[2] / "pyproject.toml"
    for package in ("src", "scripts"):
        (tmp_path / package).mkdir()
        (tmp_path / package / "__init__.py").touch()
    tests = tmp_path / "tests"
    for package in ("unit", "checks", "integration", "fixtures"):
        folder = tests / package
        folder.mkdir(parents=True)
        (folder / "__init__.py").touch()
    (tests / "__init__.py").touch()
    (tests / "check_fixtures.py").touch()
    probe = tests / "unit" / "example.py"
    command = ["lint-imports", "--no-cache", str(config)]
    probe.write_text("import tests.fixtures", encoding="utf-8")
    subprocess.run(command, cwd=tmp_path, check=True)
    probe.write_text("import tests.integration", encoding="utf-8")
    result = subprocess.run(command, cwd=tmp_path, capture_output=True, encoding="utf-8")
    assert result.returncode != 0
    assert "tests.unit.example -> tests.integration" in result.stdout


def test_unit_guards_are_scoped_to_unit_tests(tmp_path: Path) -> None:
    unit = tmp_path / "unit"
    unit.mkdir()
    shutil.copy(Path(__file__).parents[1] / "unit" / "conftest.py", unit)
    (unit / "test_guard.py").write_text(
        """import socket
import pytest
import pytest_socket

def test_guard():
    with pytest.raises(pytest_socket.SocketBlockedError):
        socket.socket()
""",
        encoding="utf-8",
    )
    (tmp_path / "test_outside.py").write_text(
        """import socket

def test_outside():
    with socket.socket() as connection:
        assert connection.fileno() != -1
""",
        encoding="utf-8",
    )
    subprocess.run(["pytest", "-q", "unit", "test_outside.py"], cwd=tmp_path, check=True)
