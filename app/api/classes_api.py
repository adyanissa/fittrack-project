
from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from app.services.class_service import ClassSessionService
from app.services.enrollment_service import EnrollmentService
from app.schemas.ClassSession_Schema import  ClassSessionCreate, ClassSessionUpdate
from app.schemas.enrollment_schema import EnrollmentCreate
from app.exceptions.errors import BadRequestError

classes_bp = Blueprint("classes", __name__)
class_service = ClassSessionService()
enrollment_service = EnrollmentService()


@classes_bp.post("/classes")
def create_class():
    """Create a new class session"""
    try:
        data = ClassSessionCreate(**request.json)
    except ValidationError as e:
        raise BadRequestError(str(e))

    class_session = class_service.create_class_session(data)
    return jsonify({"success": True, "data": class_session}), 201


@classes_bp.get("/classes/<int:class_id>")
def get_class(class_id: int):
    """Get class session by ID with enrollment info"""
    class_session = class_service.get_class_with_enrollment(class_id)
    return jsonify({"success": True, "data": class_session}), 200


@classes_bp.put("/classes/<int:class_id>")
def update_class(class_id: int):
    """Update class session"""
    try:
        data = ClassSessionUpdate(**request.json)
    except ValidationError as e:
        raise BadRequestError(str(e))

    class_session = class_service.update_class_session(class_id, data)
    return jsonify({"success": True, "data": class_session}), 200


@classes_bp.delete("/classes/<int:class_id>")
def delete_class(class_id: int):
    """Delete a class session"""
    class_service.delete_class_session(class_id)
    return jsonify({"success": True, "message": "Class session deleted"}), 200


@classes_bp.get("/classes")
def list_classes():
    """List all class sessions with pagination"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    skip = (page - 1) * per_page

    result = class_service.list_class_sessions(skip=skip, limit=per_page)
    return jsonify({"success": True, "data": result}), 200


@classes_bp.get("/classes/upcoming")
def get_upcoming_classes():
    """Get upcoming scheduled classes"""
    classes = class_service.get_upcoming_classes()
    return jsonify({"success": True, "data": classes}), 200


@classes_bp.get("/trainers/<int:trainer_id>/classes")
def get_trainer_classes(trainer_id: int):
    """Get all classes for a specific trainer"""
    classes = class_service.get_trainer_classes(trainer_id)
    return jsonify({"success": True, "data": classes}), 200


@classes_bp.post("/classes/<int:class_id>/cancel")
def cancel_class(class_id: int):
    """Cancel a class session"""
    class_session = class_service.cancel_class_session(class_id)
    return jsonify({"success": True, "data": class_session}), 200


# Enrollment endpoints within classes
@classes_bp.post("/classes/<int:class_id>/enroll")
def enroll_member(class_id: int):
    """Enroll a member in a class"""
    try:
        member_id = request.json.get('member_id')
        if not member_id:
            raise BadRequestError("member_id is required")

        data = EnrollmentCreate(class_session_id=class_id, member_id=member_id)
    except ValidationError as e:
        raise BadRequestError(str(e))

    enrollment = enrollment_service.enroll_member(data)
    return jsonify({"success": True, "data": enrollment}), 201


@classes_bp.delete("/classes/<int:class_id>/cancel-enrollment")
def cancel_enrollment(class_id: int):
    """Cancel enrollment for a member"""
    member_id = request.json.get('member_id')
    reason = request.json.get('reason')

    if not member_id:
        raise BadRequestError("member_id is required")

    enrollment = enrollment_service.cancel_enrollment_for_member(class_id, member_id, reason)
    return jsonify({"success": True, "data": enrollment}), 200


@classes_bp.get("/classes/<int:class_id>/participants")
def get_participants(class_id: int):
    """Get class participants and waitlist"""
    participants = enrollment_service.get_class_participants(class_id)
    return jsonify({"success": True, "data": participants}), 200