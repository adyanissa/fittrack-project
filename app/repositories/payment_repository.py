# app/repositories/payment_repository.py
"""
Repository for Payment entity
"""
from typing import List
from app.repositories.base_repository import BaseRepository
from app.models.payment import Payment
from app import db


class PaymentRepository(BaseRepository):
    """Repository for Payment operations"""

    def __init__(self):
        super().__init__(Payment)

    def get_by_subscription(self, subscription_id: int) -> List[Payment]:
        """Get all payments for a subscription"""
        return db.session.query(Payment).filter_by(
            subscription_id=subscription_id
        ).all()

    def get_by_status(self, status: str, skip: int = 0, limit: int = 100) -> List[Payment]:
        """Get payments by status"""
        return db.session.query(Payment).filter_by(
            status=status
        ).offset(skip).limit(limit).all()

    def get_pending_payments(self, skip: int = 0, limit: int = 100) -> List[Payment]:
        """Get all pending payments"""
        return self.get_by_status("pending", skip, limit)