from pathlib import Path

tests = Path(__file__).parent
misplaced_tests = [
    path.relative_to(tests)
    for path in tests.rglob("*.py")
    if (path.name.startswith("test_") or path.stem.endswith("_test"))
    and (
        not path.name.startswith("test_")
        or path.relative_to(tests).parts[0] not in {"unit", "integration", "checks"}
    )
]
if misplaced_tests:
    raise SystemExit(
        "Use test_*.py in tests/unit, integration or checks: " + ", ".join(map(str, misplaced_tests))
    )

misplaced = sorted(
    path.relative_to(tests)
    for path in tests.rglob("*")
    if path.suffix.lower() in {".json", ".jsonl"}
    and not path.is_relative_to(tests / "fixtures")
    and path.is_file()
)
if misplaced:
    raise SystemExit("Move test data into tests/fixtures/: " + ", ".join(map(str, misplaced)))
