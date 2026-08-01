"""Business logic layer for expense operations."""

from typing import Optional

from src.models.expense import (
    Expense,
    ExpenseCreate,
    TotalExpensesSummary,
    CategoryTotal,
)
from src.storage.json_storage import JsonFileStorage


class ExpenseService:
    """Handles business logic for expense management."""

    def __init__(self, storage: JsonFileStorage):
        self._storage = storage

    def add_expense(self, expense_data: ExpenseCreate) -> Expense:
        """Add a new expense and return the created expense with its ID."""
        return self._storage.add(
            title=expense_data.title,
            amount=expense_data.amount,
            category=expense_data.category,
            expense_date=expense_data.date,
        )

    def get_all_expenses(self) -> list[Expense]:
        """Retrieve all expenses."""
        return self._storage.get_all()

    def get_expense_by_id(self, expense_id: int) -> Optional[Expense]:
        """Retrieve a single expense by its ID."""
        return self._storage.get_by_id(expense_id)

    def get_expenses_by_category(self, category: str) -> list[Expense]:
        """Retrieve all expenses for a given category."""
        return self._storage.get_by_category(category)

    def delete_expense(self, expense_id: int) -> Optional[Expense]:
        """Delete an expense by ID. Returns the deleted expense or None."""
        return self._storage.delete(expense_id)

    def calculate_totals(self) -> TotalExpensesSummary:
        """Calculate total expenses overall and grouped by category."""
        all_expenses = self._storage.get_all()

        overall_total = sum(expense.amount for expense in all_expenses)
        overall_count = len(all_expenses)

        category_map: dict[str, dict] = {}
        for expense in all_expenses:
            category_key = expense.category
            if category_key not in category_map:
                category_map[category_key] = {"total": 0.0, "count": 0}
            category_map[category_key]["total"] += expense.amount
            category_map[category_key]["count"] += 1

        category_totals = [
            CategoryTotal(category=category, total=round(data["total"], 2), count=data["count"])
            for category, data in sorted(category_map.items())
        ]

        return TotalExpensesSummary(
            overall_total=round(overall_total, 2),
            overall_count=overall_count,
            by_category=category_totals,
        )
