from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Assignments(BaseModel):
    id: uuid.UUID
    course_id: Optional[uuid.UUID]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[datetime.time]=None
    total_marks: Optional[Union[int, float]]=None
    created_at: Optional[datetime.time]=None


class ReadAssignments(BaseModel):
    id: uuid.UUID
    course_id: Optional[uuid.UUID]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[datetime.time]=None
    total_marks: Optional[Union[int, float]]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    id: uuid.UUID
    title: Optional[str]=None
    description: Optional[str]=None
    teacher_id: Optional[uuid.UUID]=None
    created_at: Optional[datetime.time]=None


class ReadCourses(BaseModel):
    id: uuid.UUID
    title: Optional[str]=None
    description: Optional[str]=None
    teacher_id: Optional[uuid.UUID]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    id: uuid.UUID
    student_id: Optional[uuid.UUID]=None
    course_id: Optional[uuid.UUID]=None
    enrolled_at: Optional[datetime.time]=None


class ReadEnrollments(BaseModel):
    id: uuid.UUID
    student_id: Optional[uuid.UUID]=None
    course_id: Optional[uuid.UUID]=None
    enrolled_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Grades(BaseModel):
    id: uuid.UUID
    submission_id: Optional[uuid.UUID]=None
    marks: Optional[Union[int, float]]=None
    feedback: Optional[str]=None
    graded_by: Optional[uuid.UUID]=None
    graded_at: Optional[datetime.time]=None


class ReadGrades(BaseModel):
    id: uuid.UUID
    submission_id: Optional[uuid.UUID]=None
    marks: Optional[Union[int, float]]=None
    feedback: Optional[str]=None
    graded_by: Optional[uuid.UUID]=None
    graded_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class MaysonPlatformAuth(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    is_verified: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadMaysonPlatformAuth(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    is_verified: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class MaysonPlatformAuthOtp(BaseModel):
    email: Optional[str]=None
    otp: Optional[str]=None
    validity: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadMaysonPlatformAuthOtp(BaseModel):
    email: Optional[str]=None
    otp: Optional[str]=None
    validity: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Submissions(BaseModel):
    id: uuid.UUID
    assignment_id: Optional[uuid.UUID]=None
    student_id: Optional[uuid.UUID]=None
    submitted_code: Optional[str]=None
    file_url: Optional[str]=None
    submitted_at: Optional[datetime.time]=None
    status: Optional[str]=None


class ReadSubmissions(BaseModel):
    id: uuid.UUID
    assignment_id: Optional[uuid.UUID]=None
    student_id: Optional[uuid.UUID]=None
    submitted_code: Optional[str]=None
    file_url: Optional[str]=None
    submitted_at: Optional[datetime.time]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    id: uuid.UUID
    full_name: Optional[str]=None
    email: str
    password_hash: str
    role: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    id: uuid.UUID
    full_name: Optional[str]=None
    email: str
    password_hash: str
    role: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    full_name: Optional[str]=None
    email: str = Field(..., max_length=150)
    password_hash: str = Field(..., max_length=100)
    role: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    full_name: Optional[str]=None
    email: str = Field(..., max_length=150)
    password_hash: str = Field(..., max_length=100)
    role: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
