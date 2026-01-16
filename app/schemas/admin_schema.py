# app/schemas/admin_schema.py
"""
Pydantic schemas for Admin entity
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator,ConfigDict
from app.utils.validators import (validate_email_field,validate_phone_field,validate_id_number_field,validate_password_field
)


class AdminCreate(BaseModel):
    """Schema for creating a new admin"""

    full_name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., max_length=120)
    phone: str = Field(..., max_length=20)
    id_number: str = Field(..., min_length=9, max_length=9)
    password: str = Field(..., min_length=8, max_length=128)
    role: str = Field(..., min_length=4, max_length=50)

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

    @field_validator('full_name')
    def validate_full_name(cls, v):
        if not v or not v.strip():
            raise ValueError('Full name cannot be empty')
        return v.strip()

    @field_validator('role')
    def validate_role(cls, v):
        allowed = ["admin", "super_admin", "receptionist"]
        if v not in allowed:
            raise ValueError(f'Role must be one of: {", ".join(allowed)}')
        return v


class AdminUpdate(BaseModel):
    """Schema for updating admin information"""

    full_name: Optional[str] = Field(None, min_length=2, max_length=100)
    email: Optional[str] = Field(None, max_length=120)
    phone: Optional[str] = Field(None, max_length=20)
    role: Optional[str] = Field(None)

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

    @field_validator('full_name')
    def validate_full_name(cls, v):
        if v is not None and (not v or not v.strip()):
            raise ValueError('Full name cannot be empty')
        return v.strip() if v else None

    @field_validator('role')
    def validate_role(cls, v):
        if v is not None:
            allowed = ["admin", "super_admin", "receptionist"]
            if v not in allowed:
                raise ValueError(f'Role must be one of: {", ".join(allowed)}')
        return v


class AdminResponse(BaseModel):
    """Schema for admin response (without password)"""

    id: int
    full_name: str
    email: str
    phone: str
    id_number: str
    role: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AdminListResponse(BaseModel):
    """Schema for paginated admin list"""

    total: int
    page: int
    per_page: int
    admins: list[AdminResponse]