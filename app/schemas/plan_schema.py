# app/schemas/plan_schema.py
"""
Pydantic schemas for Plan entity
"""
from typing import Optional
from pydantic import BaseModel, Field, field_validator,ConfigDict


class PlanBase(BaseModel):
    """Base schema for Plan"""
    name: str = Field(..., min_length=1, max_length=100)
    type: str
    price: float = Field(..., ge=0)
    valid_days: Optional[int] = Field(None, gt=0)
    max_entries: Optional[int] = Field(None, ge=0)


class PlanCreate(PlanBase):
    """Schema for creating a plan"""

    @field_validator('name')
    def validate_name(cls, v):
        if not v or not v.strip():
            raise ValueError('Name is required')
        return v.strip()

    @field_validator('type')
    def validate_type(cls, v):
        allowed = {'monthly', 'punch_card', 'pt_package', 'yearly'}
        if v not in allowed:
            raise ValueError(f'Type must be one of: {", ".join(sorted(allowed))}')
        return v


class PlanUpdate(BaseModel):
    """Schema for updating a plan"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    type: Optional[str] = None
    price: Optional[float] = Field(None, ge=0)
    valid_days: Optional[int] = Field(None, gt=0)
    max_entries: Optional[int] = Field(None, ge=0)

    @field_validator('name')
    def validate_name(cls, v):
        if v is not None and not v.strip():
            raise ValueError('Name cannot be empty')
        return v.strip() if v else None

    @field_validator('type')
    def validate_type(cls, v):
        if v is not None:
            allowed = {'monthly', 'punch_card', 'pt_package', 'yearly'}
            if v not in allowed:
                raise ValueError(f'Type must be one of: {", ".join(sorted(allowed))}')
        return v


class PlanResponse(PlanBase):
    """Schema for plan response"""
    id: int

    model_config = ConfigDict(from_attributes=True)


class PlanListResponse(BaseModel):
    """Schema for paginated plan list"""
    total: int
    plans: list[PlanResponse]