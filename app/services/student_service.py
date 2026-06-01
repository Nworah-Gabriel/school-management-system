"""Service layer — business logic and orchestration.

Sits between the API routes and the repository. Enforces existence rules and
raises domain exceptions (never HTTP errors), keeping it framework-agnostic.
"""

from typing import List

from app.core.exceptions import StudentNotFoundError
from app.models.schemas import StudentCreate, StudentUpdate
from app.repositories.student_repository import StudentRepository


class StudentService:
    def __init__(self, repository: StudentRepository):
        self.repository = repository

    def create_student(self, data: StudentCreate) -> dict:
        return self.repository.create(data)

    def list_students(self) -> List[dict]:
        return self.repository.get_all()

    def get_student(self, student_id: int) -> dict:
        student = self.repository.get_by_id(student_id)
        if student is None:
            raise StudentNotFoundError(student_id)
        return student

    def update_student(self, student_id: int, data: StudentUpdate) -> dict:
        # Ensure it exists first so we can return a clear 404 rather than a no-op.
        self.get_student(student_id)
        return self.repository.update(student_id, data)

    def delete_student(self, student_id: int) -> None:
        if not self.repository.delete(student_id):
            raise StudentNotFoundError(student_id)
