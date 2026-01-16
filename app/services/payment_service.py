# app/services/payment_service.py
"""
Business logic for Payment operations
"""
from datetime import datetime, timezone
from typing import Dict, List
from app.repositories.payment_repository import PaymentRepository
from app.repositories.subscription_repository import SubscriptionRepository
from app.schemas.payment_schema import PaymentCreate, PaymentResponse
from app.models.payment import Payment
from app.exceptions.errors import NotFoundError, BadRequestError


class PaymentService:
    """Service for Payment business logic"""

    def __init__(self):
        self.payment_repo = PaymentRepository()
        self.subscription_repo = SubscriptionRepository()

    def create_payment(self, data: PaymentCreate) -> Dict:

        # Check subscription exists
        subscription = self.subscription_repo.get_by_id(data.subscription_id)
        if not subscription:
            raise NotFoundError("Subscription not found")

        # Create payment
        payment = Payment(
            subscription_id=data.subscription_id,
            amount=data.amount,
            status="pending",
            reference=data.reference
        )

        payment = self.payment_repo.create(payment)


        return PaymentResponse.model_validate(payment).model_dump()

    def mark_as_paid(self, payment_id: int) -> Dict:

        payment = self.payment_repo.get_by_id(payment_id)
        if not payment:
            raise NotFoundError("Payment not found")

        if payment.status == "paid":
            raise BadRequestError("Payment already marked as paid")

        # Mark as paid
        payment.status = "paid"
        payment.paid_at = datetime.now(timezone.utc)
        payment = self.payment_repo.update(payment)

        # Business logic: Activate subscription if it was in debt
        subscription = payment.subscription
        if subscription and subscription.status == "debt":
            subscription.status = "active"
            self.subscription_repo.update(subscription)

        return PaymentResponse.model_validate(payment).model_dump()

    def cancel_payment(self, payment_id: int) -> Dict:

        payment = self.payment_repo.get_by_id(payment_id)
        if not payment:
            raise NotFoundError("Payment not found")

        if payment.status == "paid":
            raise BadRequestError("Cannot cancel a paid payment")

        payment.status = "cancelled"
        payment = self.payment_repo.update(payment)

        return PaymentResponse.model_validate(payment).model_dump()

    def get_payment(self, payment_id: int) -> Dict:
        """Get payment by ID"""
        payment = self.payment_repo.get_by_id(payment_id)
        if not payment:
            raise NotFoundError("Payment not found")

        return PaymentResponse.model_validate(payment).model_dump()

    def get_payments_by_subscription(self, subscription_id: int) -> List[Dict]:
        """Get all payments for a subscription"""
        payments = self.payment_repo.get_by_subscription(subscription_id)
        return [ PaymentResponse.model_validate(p).model_dump() for p in payments]