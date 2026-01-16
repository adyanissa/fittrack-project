# app/api/trainers_api.py
"""
API endpoints for Trainer operations
"""
from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from app.services.trainer_service import TrainerService
from app.schemas.trainer_schema import TrainerCreate, TrainerUpdate
from app.exceptions.errors import BadRequestError

trainers_bp = Blueprint("trainers", __name__)
trainer_service = TrainerService()


@trainers_bp.post("/trainers")
def create_trainer():
    """Create a new trainer"""
    try:
        data = TrainerCreate(**request.json)
    except ValidationError as e:
        raise BadRequestError(str(e))

    trainer = trainer_service.create_trainer(data)
    return jsonify({"success": True, "data": trainer}), 201


@trainers_bp.get("/trainers/<int:trainer_id>")
def get_trainer(trainer_id: int):
    """Get trainer by ID"""
    trainer = trainer_service.get_trainer(trainer_id)
    return jsonify({"success": True, "data": trainer}), 200


@trainers_bp.put("/trainers/<int:trainer_id>")
def update_trainer(trainer_id: int):
    """Update trainer information"""
    try:
        data = TrainerUpdate(**request.json)
    except ValidationError as e:
        raise BadRequestError(str(e))

    trainer = trainer_service.update_trainer(trainer_id, data)
    return jsonify({"success": True, "data": trainer}), 200


@trainers_bp.delete("/trainers/<int:trainer_id>")
def delete_trainer(trainer_id: int):
    """Delete a trainer"""
    trainer_service.delete_trainer(trainer_id)
    return jsonify({"success": True, "message": "Trainer deleted"}), 200


@trainers_bp.get("/trainers")
def list_trainers():
    """List all trainers with pagination"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    skip = (page - 1) * per_page

    result = trainer_service.get_all_trainers(skip=skip, limit=per_page)
    return jsonify({"success": True, "data": result}), 200


@trainers_bp.get("/trainers/active")
def get_active_trainers():
    """Get all active trainers"""
    trainers = trainer_service.get_active_trainers()
    return jsonify({"success": True, "data": trainers}), 200


@trainers_bp.get("/trainers/specialization/<string:spec>")
def get_by_specialization(spec: str):
    """Get trainers by specialization"""
    trainers = trainer_service.get_by_specialization(spec)
    return jsonify({"success": True, "data": trainers}), 200