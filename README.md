# Calculator API

A FastAPI project that performs addition and subtraction.

## Project structure

```text
calculator/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── endpoints/
│   │   │   ├── addition.py    # Addition HTTP routes
│   │   │   └── subtraction.py # Subtraction HTTP routes
│   │       └── router.py          # Versioned route registry
│   ├── schemas/
│   │   ├── addition.py            # Addition request and response models
│   │   └── subtraction.py         # Subtraction request and response models
│   ├── services/
│   │   ├── addition.py            # Addition logic
│   │   └── subtraction.py         # Subtraction logic
│   └── main.py                    # FastAPI application
├── tests/
│   └── test_addition.py
├── .gitignore
├── pytest.ini
├── requirements.txt
└── requirements-dev.txt
```

## Setup and run

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
```

PowerShell activation:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux activation:

```bash
source .venv/bin/activate
```

Install and start the development server:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The server runs at `http://127.0.0.1:8000`. Interactive API docs are at `http://127.0.0.1:8000/docs`.

Opening `http://127.0.0.1:8000/` returns a welcome message with links to the docs and addition endpoint. The app also returns an empty `204` response for `/favicon.ico` to avoid the browser's missing-icon 404.

## Addition endpoints

Both endpoints are under `/api/v1`.

### `GET /api/v1/add?a=2&b=3`

Pass the values as query parameters. Response:

```json
{"result": 5.0}
```

## Subtraction endpoints

Both endpoints are under `/api/v1`.

### `GET /api/v1/subtract?a=5&b=3`

Pass the values as query parameters. Response:

```json
{"result": 2.0}
```

### `POST /api/v1/subtract`

Send the values in a JSON request body:

```json
{"a": 5, "b": 3}
```

Response:

```json
{"result": 2.0}
```

### `POST /api/v1/add`

Send the values in a JSON request body:

```json
{"a": 2, "b": 3}
```

Response:

```json
{"result": 5.0}
```

## Tests

Install development dependencies and run pytest:

```bash
pip install -r requirements-dev.txt
pytest
```

Pytest creates `.pytest_cache` while running. The `.gitignore` excludes it, along with Python bytecode, virtual environments, and coverage output; generated cache files should not be committed.
