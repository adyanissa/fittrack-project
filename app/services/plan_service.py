# app/services/plan_service.py
"""
Business logic for Plan operations
"""
from typing import Dict, List
from app.repositories.plan_repository import PlanRepository
from app.schemas.plan_schema import PlanCreate, PlanUpdate, PlanResponse
from app.models.plan import Plan
from app.exceptions.errors import NotFoundError


class PlanService:
    """Service for Plan business logic"""

    def __init__(self):
        self.plan_repo = PlanRepository()

    def create_plan(self, data: PlanCreate) -> Dict:

        plan = Plan(
            name=data.name,
            type=data.type,
            price=data.price,
            valid_days=data.valid_days,
            max_entries=data.max_entries,
        )

        plan = self.plan_repo.create(plan)
        return PlanResponse.model_validate(Plan).model_dump()

    def get_all_plans(self, skip: int = 0, limit: int = 100) -> Dict:
        """
        Get all plans with pagination

        Args:
            skip: Number of records to skip
            limit: Maximum number of records

        Returns:
            Dict with total and plans list
        """
        plans = self.plan_repo.get_all(skip=skip, limit=limit)
        total = self.plan_repo.count()

        return {
            "total": total,

            "plans": [ PlanResponse.model_validate(p).model_dump() for p in plans]

        }

    def get_plan(self, plan_id: int) -> Dict:
        """
        Get plan by ID

        Args:
            plan_id: Plan ID

        Returns:
            Plan data

        Raises:
            NotFoundError: If plan not found
        """
        plan = self.plan_repo.get_by_id(plan_id)
        if not plan:
            raise NotFoundError("Plan not found")

        return PlanResponse.model_validate(plan).model_dump()

    def update_plan(self, plan_id: int, data: PlanUpdate) -> Dict:
        """
        Update plan

        Args:
            plan_id: Plan ID
            data: Validated PlanUpdate schema

        Returns:
            Updated plan data

        Raises:
            NotFoundError: If plan not found
        """
        plan = self.plan_repo.get_by_id(plan_id)
        if not plan:
            raise NotFoundError("Plan not found")

        # Update only provided fields
        update_data = data.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(plan, key, value)

        plan = self.plan_repo.update(plan)
        return PlanResponse.model_validate(plan).model_dump()



    def delete_plan(self, plan_id: int) -> None:
        """
        Delete plan

        Args:
            plan_id: Plan ID

        Raises:
            NotFoundError: If plan not found
        """
        plan = self.plan_repo.get_by_id(plan_id)
        if not plan:
            raise NotFoundError("Plan not found")

        self.plan_repo.delete(plan)

    def get_plans_by_type(self, plan_type: str) -> List[Dict]:

        plans = self.plan_repo.get_by_type(plan_type)
        return [ PlanResponse.model_validate(Plan).model_dump() for p in plans]