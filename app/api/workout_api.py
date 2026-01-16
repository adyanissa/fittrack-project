# app/api/workout_api.py
"""
API endpoints for WorkoutPlan operations
"""
from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from app.services.workout_service import WorkoutService
from app.schemas.workout_schema import WorkoutPlanCreate, WorkoutPlanUpdate
from app.exceptions.errors import BadRequestError

workout_bp = Blueprint("workout", __name__)
workout_service = WorkoutService()


@workout_bp.post("/workout-plans")
def create_workout_plan():
    """Create a new workout plan with items"""
    try:
        data = WorkoutPlanCreate(**request.json)
    except ValidationError as e:
        raise BadRequestError(str(e))

    workout_plan = workout_service.create_workout_plan(data)
    return jsonify({"success": True, "data": workout_plan}), 201


@workout_bp.get("/workout-plans/<int:plan_id>")
def get_workout_plan(plan_id: int):
    """Get workout plan by ID with items"""
    include_items = request.args.get('include_items', 'true').lower() == 'true'
    workout_plan = workout_service.get_workout_plan(plan_id, include_items=include_items)
    return jsonify({"success": True, "data": workout_plan}), 200


@workout_bp.put("/workout-plans/<int:plan_id>")
def update_workout_plan(plan_id: int):
    """Update workout plan"""
    try:
        data = WorkoutPlanUpdate(**request.json)
    except ValidationError as e:
        raise BadRequestError(str(e))

    workout_plan = workout_service.update_workout_plan(plan_id, data)
    return jsonify({"success": True, "data": workout_plan}), 200


@workout_bp.delete("/workout-plans/<int:plan_id>")
def delete_workout_plan(plan_id: int):
    """Delete a workout plan"""
    workout_service.delete_workout_plan(plan_id)
    return jsonify({"success": True, "message": "Workout plan deleted"}), 200


@workout_bp.get("/members/<int:member_id>/workout-plans")
def get_member_plans(member_id: int):
    """Get all workout plans for a member"""
    plans = workout_service.get_member_plans(member_id)
    return jsonify({"success": True, "data": plans}), 200


@workout_bp.get("/members/<int:member_id>/workout-plans/active")
def get_active_plan(member_id: int):
    """Get active workout plan for a member"""
    plan = workout_service.get_member_active_plan(member_id)
    return jsonify({"success": True, "data": plan}), 200


@workout_bp.get("/trainers/<int:trainer_id>/workout-plans")
def get_trainer_plans(trainer_id: int):
    """Get all workout plans created by a trainer"""
    plans = workout_service.get_trainer_plans(trainer_id)
    return jsonify({"success": True, "data": plans}), 200


@workout_bp.post("/workout-plans/<int:plan_id>/deactivate")
def deactivate_plan(plan_id: int):
    """Deactivate a workout plan"""
    plan = workout_service.deactivate_plan(plan_id)
    return jsonify({"success": True, "data": plan}), 200