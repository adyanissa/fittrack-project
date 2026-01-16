# app/api/members_api.py
"""
API endpoints for Member operations
"""
from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from app.services.member_service import MemberService
from app.schemas.member_schema import MemberCreate, MemberUpdate
from app.exceptions.errors import BadRequestError

members_bp = Blueprint("members", __name__)
member_service = MemberService()


@members_bp.post("/members")
def create_member():
    """Create a new member"""
    try:
        data = MemberCreate(**request.json)
    except ValidationError as e:
        raise BadRequestError(str(e))

    member = member_service.create_member(data)
    return jsonify({"success": True, "data": member}), 201


@members_bp.get("/members/<int:member_id>")
def get_member(member_id: int):
    """Get member by ID"""
    member = member_service.get_member(member_id)
    return jsonify({"success": True, "data": member}), 200


@members_bp.put("/members/<int:member_id>")
def update_member(member_id: int):
    """Update member information"""
    try:
        data = MemberUpdate(**request.json)
    except ValidationError as e:
        raise BadRequestError(str(e))

    member = member_service.update_member(member_id, data)
    return jsonify({"success": True, "data": member}), 200


@members_bp.delete("/members/<int:member_id>")
def delete_member(member_id: int):
    """Delete a member"""
    member_service.delete_member(member_id)
    return jsonify({"success": True, "message": "Member deleted"}), 200


@members_bp.get("/members")
def list_members():
    """List all members with pagination"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    skip = (page - 1) * per_page

    result = member_service.get_all_members(skip=skip, limit=per_page)
    return jsonify({"success": True, "data": result}), 200


@members_bp.post("/members/<int:member_id>/activate")
def activate_member(member_id: int):
    """Activate a member"""
    member = member_service.activate_member(member_id)
    return jsonify({"success": True, "data": member}), 200