# app/schemas/subscription_schema.py
"""
Pydantic schemas for Subscription entity
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator,ConfigDict


class SubscriptionCreate(BaseModel):
    """Schema for creating a new subscription"""

    member_id: int = Field(..., gt=0)
    plan_id: int = Field(..., gt=0)
    start_date: datetime
    end_date: datetime
    remaining_entries: Optional[int] = Field(None, ge=0)

    @field_validator('end_date')
    def validate_end_date(cls, v, info):
        if 'start_date' in info.data and v <= info.data['start_date']:
            raise ValueError('End date must be after start date')
        return v

    @field_validator('remaining_entries')
    def validate_entries(cls, v):
        if v is not None and v < 0:
            raise ValueError('Remaining entries cannot be negative')
        return v


class SubscriptionUpdate(BaseModel):
    """Schema for updating subscription"""

    status: Optional[str] = None
    end_date: Optional[datetime] = None
    remaining_entries: Optional[int] = Field(None, ge=0)
    frozen_until: Optional[datetime] = None

    @field_validator('status')
    def validate_status(cls, v):
        if v is not None:
            allowed = ["active", "expired", "frozen", "debt"]
            if v not in allowed:
                raise ValueError(f'Status must be one of: {", ".join(allowed)}')
        return v

    @field_validator('remaining_entries')
    def validate_entries(cls, v):
        if v is not None and v < 0:
            raise ValueError('Remaining entries cannot be negative')
        return v


class SubscriptionResponse(BaseModel):
    """Schema for subscription response"""

    id: int
    member_id: int
    plan_id: int
    status: str
    start_date: datetime
    end_date: datetime
    remaining_entries: Optional[int] = None
    frozen_until: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class SubscriptionListResponse(BaseModel):
    """Schema for paginated subscription list"""

    total: int
    page: int
    per_page: int
    subscriptions: list[SubscriptionResponse]