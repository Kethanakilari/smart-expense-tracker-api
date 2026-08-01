"""Test configuration and shared fixtures."""

import pytest
from fastapi.testclient import TestClient

from src.main import create_app
from src.dependencies import reset_dependencies
from src.config import settings


@pytest.fixture(autouse=True)
def clean_storage(tmp_path):
    """Ensure each test starts with a clean storage state."""
    settings.STORAGE_FILE_PATH = str(tmp_path / "test_expenses.json")
    reset_dependencies()
    yield
    reset_dependencies()


@pytest.fixture
def client() -> TestClient:
    """Create a test client for the FastAPI app."""
    app = create_app()
    return TestClient(app)


@pytest.fixture
def sample_expense_data() -> dict:
    """Return sample expense payload for testing."""
    return {
        "title": "Grocery shopping",
        "amount": 52.30,
        "category": "Food",
        "date": "2026-07-28",
    }


@pytest.fixture
def multiple_expenses_data() -> list:
    """Return multiple sample expenses for bulk testing."""
    return [
        {"title": "Grocery shopping", "amount": 52.30, "category": "Food", "date": "2026-07-28"},
        {"title": "Bus pass", "amount": 75.00, "category": "Transport", "date": "2026-07-25"},
        {"title": "Restaurant dinner", "amount": 35.50, "category": "Food", "date": "2026-07-27"},
        {"title": "Netflix subscription", "amount": 15.99, "category": "Entertainment", "date": "2026-07-01"},
        {"title": "Uber ride", "amount": 22.00, "category": "Transport", "date": "2026-07-20"},
    ]
