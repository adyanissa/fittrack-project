# app/schemas/checkin_schema.py
"""
Pydantic schemas for CheckIn entity
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field,ConfigDict


class CheckInCreate(BaseModel):
    """Schema for creating a check-in"""
    member_id: int = Field(..., gt=0, description="Member ID must be positive")


class CheckInResponse(BaseModel):
    """Schema for check-in response"""
    id: int
    member_id: int
    result: str
    reason: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CheckInResultResponse(BaseModel):
    """Schema for check-in result (from check_in_member)"""
    approved: bool
    checkin_id: int
    subscription_id: int
    status: str
    remaining_entries: Optional[int] = None


class CheckInListResponse(BaseModel):
    """Schema for paginated check-in list"""
    total: int
    page: int
    per_page: int
    checkins: list[CheckInResponse]