"""
Pytest configuration and shared fixtures for Artist-OS tests.
"""

import os
import tempfile
from pathlib import Path

import pytest


@pytest.fixture(scope="session", autouse=True)
def setup_test_environment():
    """Set up test environment variables."""
    # Create temporary directories for testing
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)

        # Set environment variables for test isolation
        os.environ["ARTIST_OS_LIBRARY_PATH"] = str(temp_path / "library")
        os.environ["ARTIST_OS_CACHE_PATH"] = str(temp_path / "cache")
        os.environ["ARTIST_OS_DEBUG"] = "true"

        # Create directories
        (temp_path / "library").mkdir(parents=True, exist_ok=True)
        (temp_path / "cache").mkdir(parents=True, exist_ok=True)

        yield


@pytest.fixture
def sample_text():
    """Sample text for rendering tests."""
    return """
    Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.
    Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris.
    """


@pytest.fixture
def sample_kanban_data():
    """Sample kanban board data for tests."""
    return {
        "id": "test-board-001",
        "name": "Test Project",
        "description": "A test kanban board",
        "cards": [
            {
                "id": "card-001",
                "title": "First Task",
                "description": "Do something",
                "column": "backlog",
                "tags": ["feature"],
                "sort_order": 1.0,
            },
            {
                "id": "card-002",
                "title": "Second Task",
                "description": "Do something else",
                "column": "active",
                "tags": ["bug"],
                "sort_order": 1.0,
            },
        ],
    }
