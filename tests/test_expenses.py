"""Test suite for the Expense Tracker API endpoints."""

import pytest
from fastapi import status


class TestHealthCheck:
    """Tests for the root health check endpoint."""

    def test_health_check_returns_ok(self, client):
        response = client.get("/")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["status"] == "healthy"
        assert "service" in data
        assert "version" in data


class TestAddExpense:
    """Tests for POST /expenses/ endpoint."""

    def test_add_expense_success(self, client, sample_expense_data):
        response = client.post("/expenses/", json=sample_expense_data)
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["message"] == "Expense created successfully"
        assert data["expense"]["id"] == 1
        assert data["expense"]["title"] == sample_expense_data["title"]
        assert data["expense"]["amount"] == sample_expense_data["amount"]
        assert data["expense"]["category"] == sample_expense_data["category"]
        assert data["expense"]["date"] == sample_expense_data["date"]

    def test_add_expense_auto_increments_id(self, client, sample_expense_data):
        response1 = client.post("/expenses/", json=sample_expense_data)
        response2 = client.post("/expenses/", json=sample_expense_data)
        assert response1.json()["expense"]["id"] == 1
        assert response2.json()["expense"]["id"] == 2

    def test_add_expense_missing_title_fails(self, client):
        payload = {"amount": 50.0, "category": "Food", "date": "2026-07-28"}
        response = client.post("/expenses/", json=payload)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_add_expense_negative_amount_fails(self, client):
        payload = {"title": "Test", "amount": -10.0, "category": "Food", "date": "2026-07-28"}
        response = client.post("/expenses/", json=payload)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_add_expense_zero_amount_fails(self, client):
        payload = {"title": "Test", "amount": 0, "category": "Food", "date": "2026-07-28"}
        response = client.post("/expenses/", json=payload)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_add_expense_invalid_date_fails(self, client):
        payload = {"title": "Test", "amount": 10.0, "category": "Food", "date": "not-a-date"}
        response = client.post("/expenses/", json=payload)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_add_expense_empty_title_fails(self, client):
        payload = {"title": "", "amount": 10.0, "category": "Food", "date": "2026-07-28"}
        response = client.post("/expenses/", json=payload)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


class TestGetExpenses:
    """Tests for GET /expenses/ endpoint."""

    def test_get_all_expenses_empty(self, client):
        response = client.get("/expenses/")
        assert response.status_code == status.HTTP_200_OK
        assert response.json() == []

    def test_get_all_expenses_returns_added_items(self, client, multiple_expenses_data):
        for expense in multiple_expenses_data:
            client.post("/expenses/", json=expense)

        response = client.get("/expenses/")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data) == len(multiple_expenses_data)

    def test_filter_by_category(self, client, multiple_expenses_data):
        for expense in multiple_expenses_data:
            client.post("/expenses/", json=expense)

        response = client.get("/expenses/", params={"category": "Food"})
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data) == 2
        assert all(e["category"] == "Food" for e in data)

    def test_filter_by_category_case_insensitive(self, client, sample_expense_data):
        client.post("/expenses/", json=sample_expense_data)

        response = client.get("/expenses/", params={"category": "food"})
        assert response.status_code == status.HTTP_200_OK
        assert len(response.json()) == 1

    def test_filter_by_nonexistent_category_returns_empty(self, client, sample_expense_data):
        client.post("/expenses/", json=sample_expense_data)

        response = client.get("/expenses/", params={"category": "NonExistent"})
        assert response.status_code == status.HTTP_200_OK
        assert response.json() == []


class TestGetExpenseById:
    """Tests for GET /expenses/{expense_id} endpoint."""

    def test_get_expense_by_id_success(self, client, sample_expense_data):
        client.post("/expenses/", json=sample_expense_data)

        response = client.get("/expenses/1")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == 1
        assert data["title"] == sample_expense_data["title"]

    def test_get_expense_by_id_not_found(self, client):
        response = client.get("/expenses/999")
        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert "not found" in response.json()["detail"].lower()


class TestDeleteExpense:
    """Tests for DELETE /expenses/{expense_id} endpoint."""

    def test_delete_expense_success(self, client, sample_expense_data):
        client.post("/expenses/", json=sample_expense_data)

        response = client.delete("/expenses/1")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["message"] == "Expense deleted successfully"
        assert data["expense"]["id"] == 1

    def test_delete_expense_removes_from_list(self, client, sample_expense_data):
        client.post("/expenses/", json=sample_expense_data)
        client.delete("/expenses/1")

        response = client.get("/expenses/")
        assert response.json() == []

    def test_delete_expense_not_found(self, client):
        response = client.delete("/expenses/999")
        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert "not found" in response.json()["detail"].lower()


class TestExpenseTotals:
    """Tests for GET /expenses/totals endpoint."""

    def test_totals_empty(self, client):
        response = client.get("/expenses/totals")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["overall_total"] == 0.0
        assert data["overall_count"] == 0
        assert data["by_category"] == []

    def test_totals_with_expenses(self, client, multiple_expenses_data):
        for expense in multiple_expenses_data:
            client.post("/expenses/", json=expense)

        response = client.get("/expenses/totals")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()

        expected_total = sum(e["amount"] for e in multiple_expenses_data)
        assert data["overall_total"] == pytest.approx(expected_total, rel=1e-2)
        assert data["overall_count"] == len(multiple_expenses_data)

        assert len(data["by_category"]) == 3  # Food, Transport, Entertainment

        food_category = next(c for c in data["by_category"] if c["category"] == "Food")
        assert food_category["total"] == pytest.approx(87.80, rel=1e-2)
        assert food_category["count"] == 2

        transport_category = next(c for c in data["by_category"] if c["category"] == "Transport")
        assert transport_category["total"] == pytest.approx(97.00, rel=1e-2)
        assert transport_category["count"] == 2

    def test_totals_after_delete(self, client, sample_expense_data):
        client.post("/expenses/", json=sample_expense_data)
        client.delete("/expenses/1")

        response = client.get("/expenses/totals")
        data = response.json()
        assert data["overall_total"] == 0.0
        assert data["overall_count"] == 0
