# app/repositories/subscription_repository.py
"""
Repository for Subscription entity
"""
from typing import List, Optional
from datetime import datetime
from app.repositories.base_repository import BaseRepository
from app.models.subscriptions import Subscription
from app import db


class SubscriptionRepository(BaseRepository):
    """Repository for Subscription operations"""

    def __init__(self):
        super().__init__(Subscription)

    def get_by_member(self, member_id: int, skip: int = 0, limit: int = 100) -> List[Subscription]:
        """Get subscriptions by member ID"""
        return db.session.query(Subscription).filter_by(
            member_id=member_id
        ).offset(skip).limit(limit).all()

    def get_active_by_member(self, member_id: int) -> Optional[Subscription]:
        """Get active subscription for member"""
        return db.session.query(Subscription).filter_by(
            member_id=member_id,
            status="active"
        ).first()

    def get_by_status(self, status: str, skip: int = 0, limit: int = 100) -> List[Subscription]:
        """Get subscriptions by status"""
        return db.session.query(Subscription).filter_by(
            status=status
        ).offset(skip).limit(limit).all()

    def get_expiring_soon(self, days: int = 7, skip: int = 0, limit: int = 100) -> List[Subscription]:
        """Get subscriptions expiring in X days"""
        from datetime import timedelta
        future_date = datetime.utcnow() + timedelta(days=days)
        return db.session.query(Subscription).filter(
            Subscription.status == "active",
            Subscription.end_date <= future_date
        ).offset(skip).limit(limit).all()