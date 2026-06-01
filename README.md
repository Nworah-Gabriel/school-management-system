# School Management System — Backend API

A REST backend for managing students, built with **FastAPI** and **SQLite**,
following a clean, layered (industrial) architecture.

It supports the full set of CRUD operations:

| Action | Method & Endpoint |
| ------ | ----------------- |
| Add a new student | `POST /students` |
| View all students | `GET /students` |
| View one student | `GET /students/{id}` |
| Update a student record | `PUT /students/{id}` |
| Delete a student record | `DELETE /students/{id}` |

Each **student** has:

- **Full Name** (`full_name`)
- **Age** (`age`)
- **Class** (`class`)
- **Gender** (`gender` — one of `Male`, `Female`, `Other`)

> 📖 The interactive **Swagger UI is served from the home page** (`/`) — open the
> root URL in a browser to explore and try every endpoint.

---

## Tech Stack

- **Python 3.10+**
- **FastAPI** — web framework with automatic, interactive API docs
- **SQLite** — file-based database (no server to install), via built-in `sqlite3`
- **Uvicorn** — ASGI server

---

## Architecture

The code is organised into clear layers, each with a single responsibility.
Dependencies point inward (API → Service → Repository → DB), so business logic
stays decoupled from both the web framework and the database.

```
HTTP request
   │
   ▼
app/api/routes  ── HTTP layer: routing, status codes, exception → response
   │
   ▼
app/services    ── business logic & rules (framework-agnostic)
   │
   ▼
app/repositories ─ persistence: the only layer that knows SQL
   │
   ▼
app/db          ── SQLite connection & schema
```

```
.
├── app/
│   ├── main.py                       # App factory; Swagger UI mounted at "/"
│   ├── core/
│   │   ├── config.py                 # Centralised settings
│   │   └── exceptions.py             # Domain exceptions (e.g. StudentNotFound)
│   ├── db/
│   │   └── database.py               # SQLite connection + table creation
│   ├── models/
│   │   └── schemas.py                # Pydantic request/response contracts
│   ├── repositories/
│   │   └── student_repository.py     # SQL / persistence
│   ├── services/
│   │   └── student_service.py        # Business logic
│   └── api/
│       ├── dependencies.py           # Dependency injection wiring
│       └── routes/
│           └── students.py           # Student endpoints
├── tests/
│   └── test_api.py                   # End-to-end smoke test of every endpoint
├── requirements.txt
├── school.db                         # SQLite DB (auto-created on first run)
└── README.md
```

**Why this layout?**

- **Separation of concerns** — routes do HTTP, services do logic, repositories do SQL.
- **Testability / swappability** — the service depends on a `StudentRepository`
  abstraction (injected via `app/api/dependencies.py`), so the storage engine
  could be swapped (e.g. to Postgres) by changing one layer only.
- **Framework independence** — the service raises domain exceptions, never HTTP
  errors; a single handler in `main.py` maps them to responses.

---

## Setup & Run

### 1. Create a virtual environment and install dependencies

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Start the server

```bash
uvicorn app.main:app --reload
```

The API is now running at **http://127.0.0.1:8000**.

The database file `school.db` is created automatically on first launch — no
manual database setup is required.

### 3. Open the API documentation (home page)

- **Swagger UI (home page):** http://127.0.0.1:8000/
- **ReDoc:** http://127.0.0.1:8000/redoc
- **OpenAPI schema:** http://127.0.0.1:8000/openapi.json

You can add, view, update and delete students directly from the Swagger UI.

---

## API Reference

### Add a new student — `POST /students`

Request body:

```json
{
  "full_name": "Ada Lovelace",
  "age": 14,
  "class": "JSS 1",
  "gender": "Female"
}
```

Response `201 Created`:

```json
{
  "full_name": "Ada Lovelace",
  "age": 14,
  "class": "JSS 1",
  "gender": "Female",
  "id": 1,
  "created_at": "2026-06-01 12:00:00",
  "updated_at": "2026-06-01 12:00:00"
}
```

### View all students — `GET /students`

Response `200 OK`: an array of student objects.

### View one student — `GET /students/{id}`

Response `200 OK` with the student, or `404 Not Found`.

### Update a student record — `PUT /students/{id}`

Send only the fields you want to change (partial update supported):

```json
{
  "class": "JSS 2",
  "age": 15
}
```

Response `200 OK` with the updated student, or `404 Not Found`.

### Delete a student record — `DELETE /students/{id}`

Response `200 OK`:

```json
{ "message": "Student 1 deleted successfully" }
```

or `404 Not Found`.

---

## Example requests (cURL)

```bash
# Create
curl -X POST http://127.0.0.1:8000/students \
  -H "Content-Type: application/json" \
  -d '{"full_name":"Ada Lovelace","age":14,"class":"JSS 1","gender":"Female"}'

# List all
curl http://127.0.0.1:8000/students

# Update
curl -X PUT http://127.0.0.1:8000/students/1 \
  -H "Content-Type: application/json" \
  -d '{"class":"JSS 2"}'

# Delete
curl -X DELETE http://127.0.0.1:8000/students/1
```

---

## Running the tests

With the dependencies installed (the server does **not** need to be running —
the test drives the app in-process against a temporary database):

```bash
python -m tests.test_api
```

It exercises create → list → read → update → delete, plus validation, and
prints the result of each step.

---

## Notes

- **Database:** `school.db` is created automatically; to start fresh, delete the
  file and restart the server. Override its location with the `SCHOOL_DB_PATH`
  environment variable.
- Input is validated by Pydantic: `age` must be between 1 and 149, `gender` must
  be one of `Male` / `Female` / `Other`, and `full_name` / `class` cannot be empty.
