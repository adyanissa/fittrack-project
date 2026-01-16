# app/api/admin_api.py
"""
API endpoints for Admin operations
"""
from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from app.services.admin_service import AdminService
from app.schemas.admin_schema import AdminCreate, AdminUpdate
from app.exceptions.errors import BadRequestError

admins_bp = Blueprint("admins", __name__)
admin_service = AdminService()


@admins_bp.post("/admins")
def create_admin():
    """Create a new admin"""
    try:
        data = AdminCreate(**request.json)
    except ValidationError as e:
        raise BadRequestError(str(e))

    admin = admin_service.create_admin(data)
    return jsonify({"success": True, "data": admin}), 201


@admins_bp.get("/admins/<int:admin_id>")
def get_admin(admin_id: int):
    """Get admin by ID"""
    admin = admin_service.get_admin(admin_id)
    return jsonify({"success": True, "data": admin}), 200


@admins_bp.put("/admins/<int:admin_id>")
def update_admin(admin_id: int):
    """Update admin information"""
    try:
        data = AdminUpdate(**request.json)
    except ValidationError as e:
        raise BadRequestError(str(e))

    admin = admin_service.update_admin(admin_id, data)
    return jsonify({"success": True, "data": admin}), 200


@admins_bp.delete("/admins/<int:admin_id>")
def delete_admin(admin_id: int):
    """Delete an admin"""
    admin_service.delete_admin(admin_id)
    return jsonify({"success": True, "message": "Admin deleted"}), 200


@admins_bp.get("/admins")
def list_admins():
    """List all admins with pagination"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    skip = (page - 1) * per_page

    result = admin_service.get_all_admins(skip=skip, limit=per_page)
    return jsonify({"success": True, "data": result}), 200


@admins_bp.get("/admins/role/<string:role>")
def get_by_role(role: str):
    """Get admins by role"""
    admins = admin_service.get_by_role(role)
    return jsonify({"success": True, "data": admins}), 200


@admins_bp.get("/admins/super-admins")
def get_super_admins():
    """Get all super admins"""
    admins = admin_service.get_super_admins()
    return jsonify({"success": True, "data": admins}), 200


@admins_bp.get("/admins/receptionists")
def get_receptionists():
    """Get all receptionists"""
    admins = admin_service.get_receptionists()
    return jsonify({"success": True, "data": admins}), 200


@admins_bp.post("/admins/<int:admin_id>/change-password")
def change_password(admin_id: int):
    """Change admin password"""
    new_password = request.json.get('new_password')
    if not new_password:
        raise BadRequestError("new_password is required")

    admin = admin_service.change_password(admin_id, new_password)
    return jsonify({"success": True, "data": admin}), 200