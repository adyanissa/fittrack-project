# app/api/plans_api.py
from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from app.services.plan_service import PlanService
from app.schemas.plan_schema import PlanCreate, PlanUpdate
from app.exceptions.errors import BadRequestError

plans_bp = Blueprint("plans", __name__)
plan_service = PlanService()


@plans_bp.post("/plans")
def create_plan():
    """Create a new plan"""
    try:
        data = PlanCreate(**request.json)
    except ValidationError as e:
        raise BadRequestError(str(e))

    plan = plan_service.create_plan(data)
    return jsonify({"success": True, "data": plan}), 201


@plans_bp.get("/plans/<int:plan_id>")
def get_plan(plan_id: int):
    """Get plan by ID"""
    plan = plan_service.get_plan(plan_id)
    return jsonify({"success": True, "data": plan}), 200


@plans_bp.put("/plans/<int:plan_id>")
def update_plan(plan_id: int):
    """Update plan information"""
    try:
        data = PlanUpdate(**request.json)
    except ValidationError as e:
        raise BadRequestError(str(e))

    plan = plan_service.update_plan(plan_id, data)
    return jsonify({"success": True, "data": plan}), 200


@plans_bp.delete("/plans/<int:plan_id>")
def delete_plan(plan_id: int):
    """Delete a plan"""
    plan_service.delete_plan(plan_id)
    return jsonify({"success": True, "message": "Plan deleted"}), 200


@plans_bp.get("/plans")
def list_plans():
    """List all plans"""
    result = plan_service.get_all_plans()
    return jsonify({"success": True, "data": result}), 200


@plans_bp.get("/plans/type/<string:plan_type>")
def get_by_type(plan_type: str):
    """Get plans by type"""
    plans = plan_service.get_plans_by_type(plan_type)
    return jsonify({"success": True, "data": plans}), 200