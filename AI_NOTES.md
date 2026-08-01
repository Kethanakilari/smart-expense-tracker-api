# AI Usage Notes

This document describes how AI tools were used during the development of this project.

## Tools Used

- **Claude (Anthropic)** -- used for initial project scaffolding, code generation, and architectural decisions.

## 1. Which parts were AI-generated vs. written by me

### AI-Generated (with guidance and review)
- Initial project structure and folder layout
- Boilerplate Pydantic model definitions (`src/models/expense.py`)
- JSON storage implementation (`src/storage/json_storage.py`)
- Test fixtures in `tests/conftest.py`
- Portions of the test suite (`tests/test_expenses.py`)
- This `AI_NOTES.md` template

### Written/Designed by me
- Overall architecture decisions (layered: routers -> services -> storage)
- Choice of FastAPI for built-in OpenAPI documentation (bonus requirement)
- Decision to use JSON file storage over in-memory (persistence across restarts)
- The dependency injection pattern in `src/dependencies.py`
- Configuration management approach using `pydantic-settings`
- Endpoint URL structure and HTTP method choices
- Business logic decisions (e.g., case-insensitive category filtering)
- Test scenarios and edge cases to cover
- Review and corrections of all generated code

## 2. What I validated, tested, or changed in the AI output

- **Validated**: All Pydantic model field constraints (min_length, gt=0) to ensure proper validation
- **Tested**: Ran the full test suite to confirm all endpoints work correctly
- **Changed**: Modified the storage layer to use `model_dump(mode="json")` instead of `.dict()` for Pydantic v2 compatibility
- **Changed**: Added proper error handling for corrupted JSON files in the storage layer
- **Changed**: Ensured the `/expenses/totals` route is registered before `/{expense_id}` to avoid path conflicts in FastAPI
- **Validated**: Category filtering is case-insensitive (AI initially suggested case-sensitive matching)
- **Tested**: Edge cases like empty strings, negative amounts, and invalid dates return 422 errors

## 3. AI suggestions I decided NOT to use

- **SQLite database**: AI suggested using SQLite for persistence. I chose JSON file storage instead because the assignment explicitly says "no database is required" and a JSON file is simpler to inspect and debug.
- **Async endpoints**: AI suggested using `async def` for all endpoints. Since the storage is file-based and operations are fast, synchronous endpoints are clearer and avoid unnecessary complexity.
- **UUID for IDs**: AI suggested UUIDs. I went with auto-incrementing integers because they are easier to work with in a URL and sufficient for a personal expense tracker.
- **Separate request/response models per endpoint**: AI generated very granular models. I consolidated to keep the codebase lean while still maintaining clear separation between input (`ExpenseCreate`) and output (`Expense`, `ExpenseResponse`) models.
