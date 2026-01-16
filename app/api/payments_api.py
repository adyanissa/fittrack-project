# app/api/payments_api.py
"""
API endpoints for Payment operations
"""
from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from app.services.payment_service import PaymentService
from app.schemas.payment_schema import PaymentCreate
from app.exceptions.errors import BadRequestError

payments_bp = Blueprint("payments", __name__)
payment_service = PaymentService()


@payments_bp.post("/subscriptions/<int:subscription_id>/payments")
def create_payment(subscription_id: int):
    """Create a payment for a subscription"""
    try:
        amount = request.json.get("amount")
        reference = request.json.get("reference")

        if not amount:
            raise BadRequestError("amount is required")

        data = PaymentCreate(
            subscription_id=subscription_id,
            amount=float(amount),
            reference=reference
        )
    except ValidationError as e:
        raise BadRequestError(str(e))

    payment = payment_service.create_payment(data)
    return jsonify({"success": True, "data": payment}), 201


@payments_bp.get("/payments/<int:payment_id>")
def get_payment(payment_id: int):
    """Get payment by ID"""
    payment = payment_service.get_payment(payment_id)
    return jsonify({"success": True, "data": payment}), 200


@payments_bp.get("/subscriptions/<int:subscription_id>/payments")
def get_subscription_payments(subscription_id: int):
    """Get all payments for a subscription"""
    payments = payment_service.get_payments_by_subscription(subscription_id)
    return jsonify({"success": True, "data": payments}), 200


@payments_bp.put("/payments/<int:payment_id>/mark-paid")
def mark_as_paid(payment_id: int):
    """Mark a payment as paid"""
    payment = payment_service.mark_as_paid(payment_id)
    return jsonify({"success": True, "data": payment}), 200


@payments_bp.put("/payments/<int:payment_id>/cancel")
def cancel_payment(payment_id: int):
    """Cancel a payment"""
    payment = payment_service.cancel_payment(payment_id)
    return jsonify({"success": True, "data": payment}), 200