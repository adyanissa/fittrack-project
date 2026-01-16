# app/repositories/workout_repository.py
"""
Repositories for WorkoutPlan and WorkoutItem entities
"""
from typing import List, Optional
from app.repositories.base_repository import BaseRepository
from app.models.workout_plan import WorkoutPlan
from app.models.workout_item import WorkoutItem
from app import db


class WorkoutPlanRepository(BaseRepository):
    """Repository for WorkoutPlan operations"""

    def __init__(self):
        super().__init__(WorkoutPlan)

    def get_by_member(self, member_id: int, skip: int = 0, limit: int = 100) -> List[WorkoutPlan]:
        """Get all workout plans for a member"""
        return db.session.query(WorkoutPlan).filter_by(
            member_id=member_id
        ).order_by(WorkoutPlan.id.desc()).offset(skip).limit(limit).all()

    def get_active_by_member(self, member_id: int) -> Optional[WorkoutPlan]:
        """Get active workout plan for a member"""
        return db.session.query(WorkoutPlan).filter_by(
            member_id=member_id,
            is_active=True
        ).order_by(WorkoutPlan.id.desc()).first()

    def get_by_trainer(self, trainer_id: int, skip: int = 0, limit: int = 100) -> List[WorkoutPlan]:
        """Get all workout plans created by a trainer"""
        return db.session.query(WorkoutPlan).filter_by(
            trainer_id=trainer_id
        ).order_by(WorkoutPlan.id.desc()).offset(skip).limit(limit).all()


class WorkoutItemRepository(BaseRepository):
    """Repository for WorkoutItem operations"""

    def __init__(self):
        super().__init__(WorkoutItem)

    def get_by_plan(self, plan_id: int) -> List[WorkoutItem]:
        """Get all items for a workout plan"""
        return db.session.query(WorkoutItem).filter_by(
            plan_id=plan_id
        ).order_by(WorkoutItem.id.asc()).all()

    def delete_by_plan(self, plan_id: int) -> None:
        """Delete all items for a workout plan"""
        db.session.query(WorkoutItem).filter_by(plan_id=plan_id).delete()
        db.session.commit()