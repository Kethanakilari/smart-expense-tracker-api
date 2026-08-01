# Smart Expense Tracker API

A RESTful API to manage personal expenses, built with **Python** and **FastAPI**. Supports adding, viewing, filtering, totaling, and deleting expenses. Data is persisted to a local JSON file (no database required).

## Features

- **Add an expense** -- with title, amount, category, and date
- **View all expenses** -- list everything tracked so far
- **Filter by category** -- query expenses by category name
- **Calculate totals** -- overall sum and per-category breakdown
- **Delete an expense** -- remove by ID
- **OpenAPI/Swagger documentation** -- auto-generated interactive docs at `/docs`

## Tech Stack

- Python 3.11+
- FastAPI (web framework)
- Pydantic (data validation)
- Uvicorn (ASGI server)
- Pytest (testing)
- JSON file storage (no external database)

## Project Structure

```
smart-expense-tracker/
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── src/
│   ├── main.py
│   ├── config.py
│   ├── dependencies.py
│   ├── models/
│   │   └── expense.py
│   ├── routers/
│   │   └── expenses.py
│   ├── services/
│   │   └── expense_service.py
│   └── storage/
│       └── json_storage.py
├── tests/
│   ├── conftest.py
│   └── test_expenses.py
└── data/
    └── expenses.json (auto-created at runtime)
```

## Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd smart-expense-tracker

# Create a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Running the Server

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`

### Interactive API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Running Tests

```bash
pytest tests/ -v
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/expenses/` | Add a new expense |
| GET | `/expenses/` | Get all expenses |
| GET | `/expenses/?category=Food` | Filter expenses by category |
| GET | `/expenses/totals` | Get total expenses (overall + by category) |
| GET | `/expenses/{id}` | Get a specific expense |
| DELETE | `/expenses/{id}` | Delete an expense |

## Example Usage

### Add an expense
```bash
curl -X POST http://localhost:8000/expenses/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Grocery shopping", "amount": 52.30, "category": "Food", "date": "2026-07-28"}'
```

### Get all expenses
```bash
curl http://localhost:8000/expenses/
```

### Filter by category
```bash
curl "http://localhost:8000/expenses/?category=Food"
```

### Get totals
```bash
curl http://localhost:8000/expenses/totals
```

### Delete an expense
```bash
curl -X DELETE http://localhost:8000/expenses/1
```
