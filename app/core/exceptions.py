"""Domain-level exceptions.

The service layer raises these framework-agnostic errors; the API layer
translates them into HTTP responses. This keeps business logic decoupled from
FastAPI/HTTP concerns.
"""


class StudentNotFoundError(Exception):
    """Raised when a student with the given id does not exist."""

    def __init__(self, student_id: int):
        self.student_id = student_id
        super().__init__(f"Student {student_id} not found")
