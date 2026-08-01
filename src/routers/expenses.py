"""API route definitions for expense endpoints."""

from typing import Optional
from fastapi import APIRouter, HTTPException, Query, status

from src.models.expense import (
    Expense,
    ExpenseCreate,
    ExpenseResponse,
    TotalExpensesSummary,
)
from src.services.expense_service import ExpenseService
from src.dependencies import get_expense_service

router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.post(
    "/",
    response_model=ExpenseResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Add a new expense",
    description="Create a new expense entry. The ID is auto-generated.",
)
def add_expense(expense_data: ExpenseCreate):
    """Add a new expense to the tracker."""
    service = get_expense_service()
    created_expense = service.add_expense(expense_data)
    return ExpenseResponse(message="Expense created successfully", expense=created_expense)


@router.get(
    "/",
    response_model=list[Expense],
    summary="Get all expenses",
    description="Retrieve all expenses, optionally filtered by category.",
)
def get_expenses(category: Optional[str] = Query(None, description="Filter by category name")):
    """Get all expenses, with optional category filter."""
    service = get_expense_service()
    if category:
        return service.get_expenses_by_category(category)
    return service.get_all_expenses()


@router.get(
    "/totals",
    response_model=TotalExpensesSummary,
    summary="Get expense totals",
    description="Calculate total expenses overall and broken down by category.",
)
def get_expense_totals():
    """Calculate and return expense totals (overall and by category)."""
    service = get_expense_service()
    return service.calculate_totals()


@router.get(
    "/{expense_id}",
    response_model=Expense,
    summary="Get a specific expense",
    description="Retrieve a single expense by its ID.",
)
def get_expense(expense_id: int):
    """Get a specific expense by ID."""
    service = get_expense_service()
    expense = service.get_expense_by_id(expense_id)
    if expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Expense with id {expense_id} not found",
        )
    return expense


@router.delete(
    "/{expense_id}",
    response_model=ExpenseResponse,
    summary="Delete an expense",
    description="Delete an expense by its ID.",
)
def delete_expense(expense_id: int):
    """Delete an expense by ID."""
    service = get_expense_service()
    deleted_expense = service.delete_expense(expense_id)
    if deleted_expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Expense with id {expense_id} not found",
        )
    return ExpenseResponse(message="Expense deleted successfully", expense=deleted_expense)
