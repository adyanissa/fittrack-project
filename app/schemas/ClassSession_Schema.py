# app/schemas/class_session_schema.py
"""
Pydantic schemas for ClassSession entity
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator,ConfigDict


class ClassSessionCreate(BaseModel):
    """Schema for creating a class session"""
    title: str = Field(..., min_length=2, max_length=80)
    starts_at: datetime
    capacity: int = Field(..., gt=0, le=100)
    trainer_id: int = Field(..., gt=0)

    @field_validator('title')
    def validate_title(cls, v):
        if not v or not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip()

    @field_validator('capacity')
    def validate_capacity(cls, v):
        if v <= 0:
            raise ValueError('Capacity must be positive')
        if v > 100:
            raise ValueError('Capacity cannot exceed 100')
        return v


class ClassSessionUpdate(BaseModel):
    """Schema for updating class session"""
    title: Optional[str] = Field(None, min_length=2, max_length=80)
    starts_at: Optional[datetime] = None
    capacity: Optional[int] = Field(None, gt=0, le=100)
    status: Optional[str] = None

    @field_validator('title')
    def validate_title(cls, v):
        if v is not None and (not v or not v.strip()):
            raise ValueError('Title cannot be empty')
        return v.strip() if v else None

    @field_validator('status')
    def validate_status(cls, v):
        if v is not None:
            allowed = ["scheduled", "cancelled", "done"]
            if v not in allowed:
                raise ValueError(f'Status must be one of: {", ".join(allowed)}')
        return v

    @field_validator('capacity')
    def validate_capacity(cls, v):
        if v is not None:
            if v <= 0:
                raise ValueError('Capacity must be positive')
            if v > 100:
                raise ValueError('Capacity cannot exceed 100')
        return v


class ClassSessionResponse(BaseModel):
    """Schema for class session response"""
    id: int
    title: str
    starts_at: datetime
    capacity: int
    trainer_id: int
    status: str

    class Config:
        from_attributes = True


class ClassSessionWithEnrollmentResponse(BaseModel):
    """Schema for class session with enrollment count"""
    id: int
    title: str
    starts_at: datetime
    capacity: int
    trainer_id: int
    status: str
    enrolled_count: int
    available_spots: int

    model_config = ConfigDict(from_attributes=True)


class ClassSessionListResponse(BaseModel):
    """Schema for paginated class session list"""
    total: int
    page: int
    per_page: int
    classes: list[ClassSessionResponse]