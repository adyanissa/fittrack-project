# app/repositories/plan_repository.py
"""
Repository for Plan entity
"""
from typing import List
from app.repositories.base_repository import BaseRepository
from app.models.plan import Plan
from app import db


class PlanRepository(BaseRepository):
    """Repository for Plan operations"""

    def __init__(self):
        super().__init__(Plan)

    def get_by_type(self, plan_type: str) -> List[Plan]:
        """Get all plans by type"""
        return db.session.query(Plan).filter_by(type=plan_type).all()

    def get_active_plans(self) -> List[Plan]:
        """Get all active plans (you can add is_active field to model)"""
        return db.session.query(Plan).all()