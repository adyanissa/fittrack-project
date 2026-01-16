# app/api/enrollments_api.py
"""
API endpoints for Enrollment operations
"""
from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from app.services.enrollment_service import EnrollmentService
from app.schemas.enrollment_schema import EnrollmentCreate
from app.exceptions.errors import BadRequestError

enrollments_bp = Blueprint("enrollments", __name__)
enrollment_service = EnrollmentService()


@enrollments_bp.post("/enrollments")
def create_enrollment():
    """Create a new enrollment"""
    try:
        data = EnrollmentCreate(**request.json)
    except ValidationError as e:
        raise BadRequestError(str(e))

    enrollment = enrollment_service.enroll_member(data)
    return jsonify({"success": True, "data": enrollment}), 201


@enrollments_bp.delete("/enrollments/<int:enrollment_id>")
def cancel_enrollment(enrollment_id: int):
    """Cancel an enrollment"""
    reason = request.json.get('reason')
    enrollment = enrollment_service.cancel_enrollment(enrollment_id, reason)
    return jsonify({"success": True, "data": enrollment}), 200


@enrollments_bp.get("/members/<int:member_id>/enrollments")
def get_member_enrollments(member_id: int):
    """Get all enrollments for a member"""
    enrollments = enrollment_service.get_member_enrollments(member_id)
    return jsonify({"success": True, "data": enrollments}), 200