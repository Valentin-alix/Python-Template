from collections.abc import Generator
from pathlib import Path

import pytest
import pytest_socket


@pytest.hookimpl(wrapper=True)
def pytest_runtest_protocol(item: pytest.Item) -> Generator[None, bool, bool]:
    if not item.path.is_relative_to(Path(__file__).parent):
        return (yield)
    pytest_socket.disable_socket()
    try:
        return (yield)
    finally:
        pytest_socket.enable_socket()
