"""Pydantic models for expense data validation and serialization."""

from datetime import date as DateType
from typing import Optional
from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    """Schema for creating a new expense. The ID is auto-generated."""

    title: str = Field(..., min_length=1, max_length=200, description="Title of the expense")
    amount: float = Field(..., gt=0, description="Amount spent (must be positive)")
    category: str = Field(..., min_length=1, max_length=100, description="Category of the expense")
    date: DateType = Field(..., description="Date of the expense (YYYY-MM-DD)")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "title": "Grocery shopping",
                    "amount": 52.30,
                    "category": "Food",
                    "date": "2026-07-28",
                }
            ]
        }
    }


class Expense(BaseModel):
    """Full expense model including the auto-generated ID."""

    id: int = Field(..., description="Unique identifier for the expense")
    title: str = Field(..., description="Title of the expense")
    amount: float = Field(..., gt=0, description="Amount spent")
    category: str = Field(..., description="Category of the expense")
    date: DateType = Field(..., description="Date of the expense")


class ExpenseResponse(BaseModel):
    """Response wrapper for a single expense."""

    message: str
    expense: Expense


class CategoryTotal(BaseModel):
    """Total expenses for a specific category."""

    category: str
    total: float
    count: int


class TotalExpensesSummary(BaseModel):
    """Summary of total expenses, overall and broken down by category."""

    overall_total: float
    overall_count: int
    by_category: list[CategoryTotal]
