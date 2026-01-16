# app/services/workout_service.py

from typing import Dict, List
from app.repositories.workout_repository import WorkoutPlanRepository, WorkoutItemRepository
from app.repositories.member_repository import MemberRepository
from app.repositories.trainer_repository import TrainerRepository
from app.schemas.workout_schema import (
    WorkoutPlanCreate,
    WorkoutPlanUpdate,
    WorkoutPlanResponse,
    WorkoutPlanWithItemsResponse,
    WorkoutItemResponse
)
from app.models.workout_plan import WorkoutPlan
from app.models.workout_item import WorkoutItem
from app.exceptions.errors import NotFoundError, BadRequestError
from app import db


class WorkoutService:
    """Service for WorkoutPlan and WorkoutItem business logic"""

    def __init__(self):
        self.plan_repo = WorkoutPlanRepository()
        self.item_repo = WorkoutItemRepository()
        self.member_repo = MemberRepository()
        self.trainer_repo = TrainerRepository()

    def create_workout_plan(self, data: WorkoutPlanCreate) -> Dict:
        """
        Create a workout plan with items

        Args:
            data: Validated WorkoutPlanCreate schema (includes items)

        Returns:
            Created workout plan with items

        Raises:
            NotFoundError: If trainer or member not found
        """
        # Check trainer exists
        trainer = self.trainer_repo.get_by_id(data.trainer_id)
        if not trainer:
            raise NotFoundError("Trainer not found")

        # Check member exists
        member = self.member_repo.get_by_id(data.member_id)
        if not member:
            raise NotFoundError("Member not found")

        try:
            # Create workout plan
            workout_plan = WorkoutPlan(
                trainer_id=data.trainer_id,
                member_id=data.member_id,
                title=data.title,
                is_active=True
            )

            workout_plan = self.plan_repo.create(workout_plan)

            # Create workout items
            items = []
            for item_data in data.items:
                item = WorkoutItem(
                    plan_id=workout_plan.id,
                    exercise_name=item_data.exercise_name,
                    sets=item_data.sets,
                    reps=item_data.reps,
                    target_weight=item_data.target_weight,
                    notes=item_data.notes
                )
                item = self.item_repo.create(item)
                items.append(item)

            # Return plan with items

            plan_dict = WorkoutPlanResponse.model_validate(workout_plan).model_dump()
            plan_dict['items'] = [WorkoutPlanResponse.model_validate(i).model_dump() for i in items]

            return plan_dict

        except Exception as e:
            db.session.rollback()
            raise

    def get_workout_plan(self, plan_id: int, include_items: bool = True) -> Dict:
        """
        Get workout plan by ID

        Args:
            plan_id: Workout plan ID
            include_items: Whether to include items

        Returns:
            Workout plan data

        Raises:
            NotFoundError: If plan not found
        """
        workout_plan = self.plan_repo.get_by_id(plan_id)
        if not workout_plan:
            raise NotFoundError("Workout plan not found")

        if include_items:
            items = self.item_repo.get_by_plan(plan_id)
            plan_dict = WorkoutPlanResponse.model_validate(workout_plan).model_dump()
            plan_dict['items'] = [WorkoutPlanResponse.model_validate(i).model_dump() for i in items]
            return plan_dict

        return WorkoutPlanResponse.model_validate(workout_plan).model_dump()

    def get_member_active_plan(self, member_id: int) -> Dict:
        """
        Get active workout plan for a member

        Args:
            member_id: Member ID

        Returns:
            Active workout plan with items

        Raises:
            NotFoundError: If member or plan not found
        """
        member = self.member_repo.get_by_id(member_id)
        if not member:
            raise NotFoundError("Member not found")

        workout_plan = self.plan_repo.get_active_by_member(member_id)
        if not workout_plan:
            raise NotFoundError("No active workout plan found")

        # Get items
        items = self.item_repo.get_by_plan(workout_plan.id)

        plan_dict = WorkoutPlanResponse.model_validate(workout_plan).model_dump()
        plan_dict['items'] = [WorkoutPlanResponse.model_validate(i).model_dump() for i in items]

        return plan_dict

    def get_member_plans(self, member_id: int, skip: int = 0, limit: int = 20) -> List[Dict]:
        """Get all workout plans for a member"""
        plans = self.plan_repo.get_by_member(member_id, skip=skip, limit=limit)
        return [WorkoutPlanResponse.model_validate(p).model_dump() for p in plans]

    def get_trainer_plans(self, trainer_id: int, skip: int = 0, limit: int = 20) -> List[Dict]:
        """Get all workout plans created by a trainer"""
        plans = self.plan_repo.get_by_trainer(trainer_id, skip=skip, limit=limit)
        return [WorkoutPlanResponse.model_validate(p).model_dump() for p in plans]

    def update_workout_plan(self, plan_id: int, data: WorkoutPlanUpdate) -> Dict:
        """
        Update workout plan

        Args:
            plan_id: Workout plan ID
            data: Validated WorkoutPlanUpdate schema

        Returns:
            Updated workout plan

        Raises:
            NotFoundError: If plan not found
        """
        workout_plan = self.plan_repo.get_by_id(plan_id)
        if not workout_plan:
            raise NotFoundError("Workout plan not found")

        # Update only provided fields
        update_data = data.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(workout_plan, key, value)

        workout_plan = self.plan_repo.update(workout_plan)

        return WorkoutPlanResponse.model_validate(workout_plan).model_dump()

    def deactivate_plan(self, plan_id: int) -> Dict:
        """Deactivate a workout plan"""
        workout_plan = self.plan_repo.get_by_id(plan_id)
        if not workout_plan:
            raise NotFoundError("Workout plan not found")

        workout_plan.is_active = False
        workout_plan = self.plan_repo.update(workout_plan)

        return WorkoutPlanResponse.model_validate(workout_plan).model_dump()

    def delete_workout_plan(self, plan_id: int) -> None:
        """
        Delete a workout plan and its items

        Args:
            plan_id: Workout plan ID

        Raises:
            NotFoundError: If plan not found
        """
        workout_plan = self.plan_repo.get_by_id(plan_id)
        if not workout_plan:
            raise NotFoundError("Workout plan not found")

        # Delete items first (cascade should handle this, but explicit is better)
        self.item_repo.delete_by_plan(plan_id)

        # Delete plan
        self.plan_repo.delete(workout_plan)