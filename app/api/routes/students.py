"""Student API routes — the HTTP layer.

Thin handlers: they delegate to the service and translate domain exceptions
into HTTP responses. No business logic or SQL lives here.
"""

from typing import List

from fastapi import APIRouter, Depends, status

from app.api.dependencies import get_student_service
from app.models.schemas import Message, Student, StudentCreate, StudentUpdate
from app.services.student_service import StudentService

router = APIRouter(prefix="/students", tags=["Students"])


@router.post(
    "",
    response_model=Student,
    status_code=status.HTTP_201_CREATED,
    summary="Add a new student",
)
def add_student(
    payload: StudentCreate,
    service: StudentService = Depends(get_student_service),
):
    return service.create_student(payload)


@router.get("", response_model=List[Student], summary="View all students")
def list_students(service: StudentService = Depends(get_student_service)):
    return service.list_students()


@router.get("/{student_id}", response_model=Student, summary="View a single student")
def get_student(
    student_id: int,
    service: StudentService = Depends(get_student_service),
):
    return service.get_student(student_id)


@router.put("/{student_id}", response_model=Student, summary="Update a student record")
def update_student(
    student_id: int,
    payload: StudentUpdate,
    service: StudentService = Depends(get_student_service),
):
    return service.update_student(student_id, payload)


@router.delete("/{student_id}", response_model=Message, summary="Delete a student record")
def delete_student(
    student_id: int,
    service: StudentService = Depends(get_student_service),
):
    service.delete_student(student_id)
    return Message(message=f"Student {student_id} deleted successfully")
