"""
PyTest Fixtures.
"""

from typing import Any

import pytest
from cement import fs
from pytest import FixtureRequest

pytest_plugins = [
    "tests.ape.tests.fixtures",
    "tests.ecocli.fixtures",
    "tests.ecocore.fixtures",
]


@pytest.fixture(scope="function")
def tmp(request: FixtureRequest) -> Any:
    """Create a `tmp` object that generates a unique temporary directory, and
    file for each test function that requires it."""
    t = fs.Tmp()
    yield t
    t.remove()
