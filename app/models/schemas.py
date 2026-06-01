"""Pydantic schemas defining request/response contracts for students."""

from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class Gender(str, Enum):
    male = "Male"
    female = "Female"
    other = "Other"


class StudentBase(BaseModel):
    # ``class`` is a reserved Python keyword, so the field is named
    # ``student_class`` internally but exposed as ``class`` in the JSON API.
    model_config = ConfigDict(populate_by_name=True)

    full_name: str = Field(..., min_length=1, max_length=120, examples=["Ada Lovelace"])
    age: int = Field(..., gt=0, lt=150, examples=[14])
    student_class: str = Field(..., alias="class", min_length=1, max_length=50, examples=["JSS 1"])
    gender: Gender = Field(..., examples=["Female"])


class StudentCreate(StudentBase):
    """Payload for creating a student — all fields required."""


class StudentUpdate(BaseModel):
    """Payload for updating a student — every field optional (partial update)."""

    model_config = ConfigDict(populate_by_name=True)

    full_name: Optional[str] = Field(None, min_length=1, max_length=120)
    age: Optional[int] = Field(None, gt=0, lt=150)
    student_class: Optional[str] = Field(None, alias="class", min_length=1, max_length=50)
    gender: Optional[Gender] = None


class Student(StudentBase):
    """Full student record returned by the API."""

    model_config = ConfigDict(populate_by_name=True, from_attributes=True)

    id: int
    created_at: str
    updated_at: str


class Message(BaseModel):
    """Simple message response (e.g. for delete)."""

    message: str
