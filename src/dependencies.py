"""Dependency management for the application."""

from src.storage.json_storage import JsonFileStorage
from src.services.expense_service import ExpenseService
from src.config import settings

_storage = None
_expense_service = None


def get_storage() -> JsonFileStorage:
    """Get or create the storage instance."""
    global _storage
    if _storage is None:
        _storage = JsonFileStorage(file_path=settings.STORAGE_FILE_PATH)
    return _storage


def get_expense_service() -> ExpenseService:
    """Get or create the expense service instance."""
    global _expense_service
    if _expense_service is None:
        _expense_service = ExpenseService(storage=get_storage())
    return _expense_service


def reset_dependencies() -> None:
    """Reset all dependencies (used for testing)."""
    global _storage, _expense_service
    _storage = None
    _expense_service = None
