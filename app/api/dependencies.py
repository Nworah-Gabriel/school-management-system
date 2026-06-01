"""FastAPI dependency providers.

Wires the repository into the service so route handlers depend on an
abstraction (``StudentService``) rather than constructing it themselves. This
is also the seam where you'd inject mocks in unit tests.
"""

from app.repositories.student_repository import StudentRepository
from app.services.student_service import StudentService


def get_student_service() -> StudentService:
    return StudentService(StudentRepository())
