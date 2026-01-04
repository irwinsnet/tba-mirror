"""Test fixtures and utilities."""

import pathlib
import shutil
import tomllib

import rich

import pytest


TEST_FOLDER = pathlib.Path(__file__).parent
DATA_FOLDER = TEST_FOLDER / "data"
OUTPUT_FOLDER = TEST_FOLDER / "output"


@pytest.fixture
def empty_folder() -> pathlib.Path:
    """Create a new, empty folder for output files."""
    if not OUTPUT_FOLDER.exists():
        OUTPUT_FOLDER.mkdir(parents=True)
    for item in OUTPUT_FOLDER.iterdir():
        if item.is_file():
            item.unlink()
        else:
            shutil.rmtree(item, ignore_errors=True)
    return OUTPUT_FOLDER


@pytest.fixture
def tba_key() -> str:
    """Get a TBA READ API authorization key."""
    with open(DATA_FOLDER / "auth.toml", "rb") as toml_file:
        settings = tomllib.load(toml_file)
    return settings["tba_key"]