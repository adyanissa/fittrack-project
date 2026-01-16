# app/api/subscriptions_api.py
"""
API endpoints for Subscription operations
"""
from flask import Blueprint, request, jsonify
from datetime import datetime
from pydantic import ValidationError
from app.services.subscription_service import SubscriptionService
from app.exceptions.errors import BadRequestError

subscriptions_bp = Blueprint("subscriptions", __name__)
subscription_service = SubscriptionService()


@subscriptions_bp.post("/members/<int:member_id>/subscriptions")
def assign_subscription(member_id: int):
    """Assign a subscription plan to a member"""
    plan_id = request.json.get("plan_id")
    if not plan_id:
        raise BadRequestError("plan_id is required")

    subscription = subscription_service.assign_subscription(member_id, int(plan_id))
    return jsonify({"success": True, "data": subscription}), 201


@subscriptions_bp.get("/subscriptions/<int:subscription_id>")
def get_subscription(subscription_id: int):
    """Get subscription by ID"""
    subscription = subscription_service.get_subscription(subscription_id)
    return jsonify({"success": True, "data": subscription}), 200


@subscriptions_bp.get("/members/<int:member_id>/subscriptions")
def get_member_subscriptions(member_id: int):
    """Get all subscriptions for a member"""
    subscriptions = subscription_service.get_member_subscriptions(member_id)
    return jsonify({"success": True, "data": subscriptions}), 200


@subscriptions_bp.get("/members/<int:member_id>/subscription-status")
def get_subscription_status(member_id: int):
    """Get current subscription status for a member"""
    status = subscription_service.get_subscription_status(member_id)
    return jsonify({"success": True, "data": status}), 200


@subscriptions_bp.put("/subscriptions/<int:subscription_id>/freeze")
def freeze_subscription(subscription_id: int):
    """Freeze a subscription until a specific date"""
    frozen_until_str = request.json.get("frozen_until")
    if not frozen_until_str:
        raise BadRequestError("frozen_until is required (ISO format)")

    try:
        frozen_until = datetime.fromisoformat(frozen_until_str)
    except ValueError:
        raise BadRequestError("frozen_until must be valid ISO datetime")

    subscription = subscription_service.freeze_subscription(subscription_id, frozen_until)
    return jsonify({"success": True, "data": subscription}), 200


@subscriptions_bp.put("/subscriptions/<int:subscription_id>/unfreeze")
def unfreeze_subscription(subscription_id: int):
    """Unfreeze a subscription"""
    subscription = subscription_service.unfreeze_subscription(subscription_id)
    return jsonify({"success": True, "data": subscription}), 200