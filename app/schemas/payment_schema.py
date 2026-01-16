# app/schemas/payment_schema.py
"""
Pydantic schemas for Payment entity
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator,ConfigDict


class PaymentCreate(BaseModel):
    """Schema for creating a payment"""

    subscription_id: int = Field(..., gt=0)
    amount: float = Field(..., gt=0)
    reference: Optional[str] = Field(None, max_length=120)

    @field_validator('amount')
    def validate_amount(cls, v):
        if v <= 0:
            raise ValueError('Amount must be greater than 0')
        return v


class PaymentResponse(BaseModel):
    """Schema for payment response"""

    id: int
    subscription_id: int
    amount: float
    status: str
    paid_at: Optional[datetime] = None
    reference: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class PaymentListResponse(BaseModel):
    """Schema for paginated payment list"""

    total: int
    page: int
    per_page: int
    payments: list[PaymentResponse]