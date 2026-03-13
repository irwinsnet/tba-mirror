"""Test general Blue Mirror features."""

import pathlib

import pytest
import rich  # noqa: F401

from tba_mirror import lib


# pytestmark = pytest.mark.skip("Avoid excessive calls to TBA.")


def test_get_status(tba_key: str, empty_folder: pathlib.Path) -> None:
    """Get a routine status report from TBA."""
    # Arrange
    assert tba_key is not None
    mirror = lib.Mirror(empty_folder, tba_key)
    # Act
    response = mirror._get_from_tba("status")
    # Assert
    assert isinstance(response, dict)


def test_paths(empty_folder: pathlib.Path) -> None:
    """Convert TBA routes to filesystem paths."""
    # Arrange
    mirror = lib.Mirror(empty_folder)
    # Act, Assert
    for route in [
        "status",
        "district/pnw2025",
        "districts/2024",
        "event/2025wasno"
    ]:
        assert isinstance(mirror._route_to_path(route), pathlib.Path)


def test_download(empty_folder: pathlib.Path, tba_key: str) -> None:
    """Cache district data."""
    # Arrange
    mirror = lib.Mirror(empty_folder, tba_key)
    route = "districts/2025"
    # Act
    data = mirror.get(route)
    assert isinstance(data, list)
    assert mirror._is_downloaded(route)


def test_retrieve(empty_folder: pathlib.Path, tba_key: str) -> None:
    """Verify data can be retrieved from cache."""
    # Arrange
    mirror = lib.Mirror(empty_folder, tba_key)
    route = "districts/2025"
    mirror.get(route)
    # Act
    data = mirror._retrieve(route)
    assert isinstance(data, list)


def test_mirror(tba_key: str) -> None:
    """Run a test."""
    mirror = lib.Mirror(pathlib.Path(r"C:\Users\stacy\analytics\tba\mirror"), tba_key)
    print()
    rich.print(mirror.get("districts/2025"))
