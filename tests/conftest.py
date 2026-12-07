from __future__ import annotations

from pathlib import Path

import pytest

from xtr_console import SHELL_VERBOSITY

# The kernel's own plugin keeps the factory code of every kernel a test builds out of this
# package's directory.
pytest_plugins = ["xtr_dependency_injection.testing.pytest_plugin"]


def pytest_configure(config: pytest.Config) -> None:
    # tmp_path directories stay in the package's own .tmp/, never in the system temp
    # directory, wherever pytest is started from. An explicit --basetemp still wins.
    chosen: object = config.getoption("basetemp")
    if chosen is None:
        scratch = Path(__file__).resolve().parents[1] / ".tmp"
        scratch.mkdir(exist_ok=True)
        config.option.basetemp = str(scratch / "pytest")


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


@pytest.fixture(autouse=True)
def shell_verbosity_unset(monkeypatch: pytest.MonkeyPatch) -> None:
    # Set, then delete: monkeypatch only restores a variable it has recorded,
    # and Application.run() writes this one back for the whole process.
    monkeypatch.setenv(SHELL_VERBOSITY, "0")
    monkeypatch.delenv(SHELL_VERBOSITY)
