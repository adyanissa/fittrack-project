# app/schemas/enrollment_schema.py
"""
Pydantic schemas for Enrollment entity
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field,ConfigDict


class EnrollmentCreate(BaseModel):
    """Schema for creating an enrollment"""

    class_session_id: int = Field(..., gt=0)
    member_id: int = Field(..., gt=0)


class EnrollmentResponse(BaseModel):
    """Schema for enrollment response"""

    id: int
    class_session_id: int
    member_id: int
    status: str
    created_at: datetime
    canceled_at: Optional[datetime] = None
    cancel_reason: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class EnrollmentListResponse(BaseModel):
    """Schema for enrollment list with participants and waitlist"""

    class_session_id: int
    capacity: int
    enrolled_count: int
    waitlist_count: int
    participants: list[EnrollmentResponse]
    waitlist: list[EnrollmentResponse]