"""JSON file-based storage for expense persistence."""

import json
from pathlib import Path
from datetime import date as DateType
from typing import Optional

from src.models.expense import Expense


class JsonFileStorage:
    """Manages expense persistence using a local JSON file."""

    def __init__(self, file_path: str = "data/expenses.json"):
        self._file_path = Path(file_path)
        self._expenses: list[Expense] = []
        self._next_id: int = 1
        self._load()

    def _load(self) -> None:
        """Load expenses from the JSON file if it exists."""
        if self._file_path.exists():
            try:
                raw_data = json.loads(self._file_path.read_text(encoding="utf-8"))
                self._expenses = [
                    Expense(**item) for item in raw_data.get("expenses", [])
                ]
                self._next_id = raw_data.get("next_id", 1)
            except (json.JSONDecodeError, KeyError, ValueError):
                self._expenses = []
                self._next_id = 1
        else:
            self._expenses = []
            self._next_id = 1

    def _save(self) -> None:
        """Persist current expenses to the JSON file."""
        self._file_path.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "next_id": self._next_id,
            "expenses": [
                expense.model_dump(mode="json") for expense in self._expenses
            ],
        }
        self._file_path.write_text(
            json.dumps(data, indent=2, default=str), encoding="utf-8"
        )

    def get_all(self) -> list[Expense]:
        """Return all stored expenses."""
        return list(self._expenses)

    def get_by_id(self, expense_id: int) -> Optional[Expense]:
        """Find and return an expense by its ID."""
        for expense in self._expenses:
            if expense.id == expense_id:
                return expense
        return None

    def get_by_category(self, category: str) -> list[Expense]:
        """Return all expenses matching the given category (case-insensitive)."""
        category_lower = category.lower()
        return [
            expense
            for expense in self._expenses
            if expense.category.lower() == category_lower
        ]

    def add(self, title: str, amount: float, category: str, expense_date: DateType) -> Expense:
        """Create a new expense with an auto-generated ID and persist it."""
        new_expense = Expense(
            id=self._next_id,
            title=title,
            amount=amount,
            category=category,
            date=expense_date,
        )
        self._next_id += 1
        self._expenses.append(new_expense)
        self._save()
        return new_expense

    def delete(self, expense_id: int) -> Optional[Expense]:
        """Delete an expense by ID. Returns the deleted expense or None."""
        for index, expense in enumerate(self._expenses):
            if expense.id == expense_id:
                removed = self._expenses.pop(index)
                self._save()
                return removed
        return None

    def clear(self) -> None:
        """Remove all expenses (useful for testing)."""
        self._expenses = []
        self._next_id = 1
        self._save()
