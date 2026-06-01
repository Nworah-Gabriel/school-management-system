"""Repository layer — the only place that knows SQL.

Encapsulates all persistence for students. Returns plain dicts so the layers
above it (services, API) stay storage-agnostic; swapping SQLite for Postgres
would only touch this file.
"""

from typing import List, Optional

from app.db.database import get_db
from app.models.schemas import StudentCreate, StudentUpdate


class StudentRepository:
    def create(self, data: StudentCreate) -> dict:
        with get_db() as conn:
            cur = conn.execute(
                """
                INSERT INTO students (full_name, age, student_class, gender)
                VALUES (?, ?, ?, ?)
                """,
                (data.full_name, data.age, data.student_class, data.gender.value),
            )
            new_id = cur.lastrowid
        return self.get_by_id(new_id)

    def get_all(self) -> List[dict]:
        with get_db() as conn:
            rows = conn.execute("SELECT * FROM students ORDER BY id ASC").fetchall()
        return [dict(row) for row in rows]

    def get_by_id(self, student_id: int) -> Optional[dict]:
        with get_db() as conn:
            row = conn.execute(
                "SELECT * FROM students WHERE id = ?", (student_id,)
            ).fetchone()
        return dict(row) if row else None

    def update(self, student_id: int, data: StudentUpdate) -> Optional[dict]:
        # Only touch the fields the client actually sent (partial update).
        fields = data.model_dump(exclude_unset=True)
        if fields.get("gender") is not None:
            fields["gender"] = fields["gender"].value

        if not fields:
            return self.get_by_id(student_id)

        columns = ", ".join(f"{key} = ?" for key in fields)
        values = list(fields.values()) + [student_id]

        with get_db() as conn:
            conn.execute(
                f"UPDATE students SET {columns}, updated_at = datetime('now') WHERE id = ?",
                values,
            )
        return self.get_by_id(student_id)

    def delete(self, student_id: int) -> bool:
        with get_db() as conn:
            cur = conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
            return cur.rowcount > 0
