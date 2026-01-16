# app/schemas/trainer_schema.py
"""
Pydantic schemas for Trainer entity
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator,ConfigDict
from app.utils.validators import (
    validate_email_field,
    validate_phone_field,
    validate_id_number_field,
    validate_password_field
)


class TrainerCreate(BaseModel):
    """Schema for creating a new trainer"""

    full_name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., max_length=120)
    phone: str = Field(..., max_length=20)
    id_number: str = Field(..., min_length=9, max_length=9)
    password: str = Field(..., min_length=8, max_length=128)
    specialization: str = Field(..., min_length=2, max_length=100)
    certification: Optional[str] = Field(None, max_length=200)
    hourly_rate: Optional[float] = Field(None, ge=0)

    @field_validator('email')
    def validate_email(cls, v):
        return validate_email_field(v)

    @field_validator('phone')
    def validate_phone(cls, v):
        return validate_phone_field(v)

    @field_validator('id_number')
    def validate_id_number(cls, v):
        return validate_id_number_field(v)

    @field_validator('password')
    def validate_password(cls, v):
        return validate_password_field(v)

    @field_validator('full_name', 'specialization')
    def validate_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError('Field cannot be empty')
        return v.strip()

    @field_validator('hourly_rate')
    def validate_hourly_rate(cls, v):
        if v is not None and v < 0:
            raise ValueError('Hourly rate cannot be negative')
        return v


class TrainerUpdate(BaseModel):
    """Schema for updating trainer information"""

    full_name: Optional[str] = Field(None, min_length=2, max_length=100)
    email: Optional[str] = Field(None, max_length=120)
    phone: Optional[str] = Field(None, max_length=20)
    specialization: Optional[str] = Field(None, min_length=2, max_length=100)
    certification: Optional[str] = Field(None, max_length=200)
    hourly_rate: Optional[float] = Field(None, ge=0)
    is_active: Optional[bool] = None

    @field_validator('email')
    def validate_email(cls, v):
        if v is not None:
            return validate_email_field(v)
        return v

    @field_validator('phone')
    def validate_phone(cls, v):
        if v is not None:
            return validate_phone_field(v)
        return v

    @field_validator('full_name', 'specialization')
    def validate_not_empty(cls, v):
        if v is not None and (not v or not v.strip()):
            raise ValueError('Field cannot be empty')
        return v.strip() if v else None

    @field_validator('hourly_rate')
    def validate_hourly_rate(cls, v):
        if v is not None and v < 0:
            raise ValueError('Hourly rate cannot be negative')
        return v


class TrainerResponse(BaseModel):
    """Schema for trainer response (without password)"""

    id: int
    full_name: str
    email: str
    phone: str
    id_number: str
    specialization: str
    certification: Optional[str] = None
    hourly_rate: Optional[float] = None
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TrainerListResponse(BaseModel):
    """Schema for paginated trainer list"""

    total: int
    page: int
    per_page: int
    trainers: list[TrainerResponse]