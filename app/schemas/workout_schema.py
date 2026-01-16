# app/schemas/workout_schema.py
"""
Pydantic schemas for WorkoutPlan and WorkoutItem entities
"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, field_validator,ConfigDict


# ============= WorkoutItem Schemas =============

class WorkoutItemBase(BaseModel):
    """Base schema for WorkoutItem"""
    exercise_name: str = Field(..., min_length=2, max_length=100)
    sets: int = Field(..., gt=0, le=10)
    reps: int = Field(..., gt=0, le=100)
    target_weight: Optional[float] = Field(None, ge=0)
    notes: Optional[str] = Field(None, max_length=500)


class WorkoutItemCreate(WorkoutItemBase):
    """Schema for creating a workout item"""

    @field_validator('exercise_name')
    def validate_exercise_name(cls, v):
        if not v or not v.strip():
            raise ValueError('Exercise name cannot be empty')
        return v.strip()


class WorkoutItemResponse(WorkoutItemBase):
    """Schema for workout item response"""
    id: int
    plan_id: int

    class Config:
        from_attributes = True


# ============= WorkoutPlan Schemas =============

class WorkoutPlanCreate(BaseModel):
    """Schema for creating a workout plan"""
    trainer_id: int = Field(..., gt=0)
    member_id: int = Field(..., gt=0)
    title: str = Field(..., min_length=2, max_length=200)
    items: List[WorkoutItemCreate] = Field(..., min_length=1)

    @field_validator('title')
    def validate_title(cls, v):
        if not v or not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip()

    @field_validator('items')
    def validate_items(cls, v):
        if not v:
            raise ValueError('Items list cannot be empty')
        return v


class WorkoutPlanUpdate(BaseModel):
    """Schema for updating a workout plan"""
    title: Optional[str] = Field(None, min_length=2, max_length=200)
    is_active: Optional[bool] = None

    @field_validator('title')
    def validate_title(cls, v):
        if v is not None and (not v or not v.strip()):
            raise ValueError('Title cannot be empty')
        return v.strip() if v else None


class WorkoutPlanResponse(BaseModel):
    """Schema for workout plan response (without items)"""
    id: int
    member_id: int
    trainer_id: int
    title: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class WorkoutPlanWithItemsResponse(WorkoutPlanResponse):
    """Schema for workout plan response with items"""
    items: List[WorkoutItemResponse]


class WorkoutPlanListResponse(BaseModel):
    """Schema for paginated workout plan list"""
    total: int
    page: int
    per_page: int
    plans: List[WorkoutPlanResponse]