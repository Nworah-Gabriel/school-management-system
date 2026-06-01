"""End-to-end smoke test for the School Management System API.

Drives the FastAPI app in-process (no running server needed) through the full
CRUD lifecycle. Uses a temporary database so it never touches ``school.db``.

Run with:  python -m tests.test_api      (or: pytest)
"""

import os
import tempfile

# Point the app at a throwaway database BEFORE importing it.
_tmp_db = os.path.join(tempfile.gettempdir(), "school_test.db")
if os.path.exists(_tmp_db):
    os.remove(_tmp_db)
os.environ["SCHOOL_DB_PATH"] = _tmp_db

from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402


def test_student_lifecycle():
    # Using TestClient as a context manager triggers the startup (lifespan)
    # event, which creates the database table.
    with TestClient(app) as client:
        # 1. Add a new student
        payload = {"full_name": "Ada Lovelace", "age": 14, "class": "JSS 1", "gender": "Female"}
        r = client.post("/students", json=payload)
        assert r.status_code == 201, r.text
        student = r.json()
        sid = student["id"]
        assert student["full_name"] == "Ada Lovelace"
        assert student["class"] == "JSS 1"
        print(f"[CREATE] 201 -> id={sid}: {student}")

        # 2. View all students
        r = client.get("/students")
        assert r.status_code == 200, r.text
        assert any(s["id"] == sid for s in r.json())
        print(f"[LIST]   200 -> {len(r.json())} student(s)")

        # 3. View one student
        r = client.get(f"/students/{sid}")
        assert r.status_code == 200, r.text
        print(f"[READ]   200 -> {r.json()}")

        # 4. Update a student record (partial)
        r = client.put(f"/students/{sid}", json={"class": "JSS 2", "age": 15})
        assert r.status_code == 200, r.text
        updated = r.json()
        assert updated["class"] == "JSS 2" and updated["age"] == 15
        print(f"[UPDATE] 200 -> {updated}")

        # 5. Delete a student record
        r = client.delete(f"/students/{sid}")
        assert r.status_code == 200, r.text
        print(f"[DELETE] 200 -> {r.json()}")

        # 6. Confirm it is gone
        r = client.get(f"/students/{sid}")
        assert r.status_code == 404, r.text
        print(f"[VERIFY] 404 -> student {sid} no longer exists")

        # 7. Validation: bad gender should be rejected
        r = client.post(
            "/students",
            json={"full_name": "X", "age": 10, "class": "A", "gender": "Robot"},
        )
        assert r.status_code == 422, r.text
        print("[VALID]  422 -> invalid gender rejected")


if __name__ == "__main__":
    test_student_lifecycle()
    print("\nAll smoke tests passed ✅")
