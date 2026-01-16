# app/api/checkins_api.py
"""
API endpoints for CheckIn operations
"""
from flask import Blueprint, jsonify
from app.services.checkin_service import CheckInService

checkins_bp = Blueprint("checkins", __name__)
checkin_service = CheckInService()


@checkins_bp.post("/members/<int:member_id>/checkin")
def check_in_member(member_id: int):
    """Check in a member to the gym"""
    result = checkin_service.check_in_member(member_id)
    return jsonify({"success": True, "data": result}), 200


@checkins_bp.get("/members/<int:member_id>/checkins")
def get_member_checkins(member_id: int):
    """Get check-in history for a member"""
    checkins = checkin_service.get_member_checkins(member_id)
    return jsonify({"success": True, "data": checkins}), 200


@checkins_bp.get("/checkins/<int:checkin_id>")
def get_checkin(checkin_id: int):
    """Get check-in by ID"""
    checkin = checkin_service.get_checkin(checkin_id)
    return jsonify({"success": True, "data": checkin}), 200