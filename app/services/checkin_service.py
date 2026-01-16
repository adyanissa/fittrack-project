# app/services/checkin_service.py
"""
Business logic for CheckIn operations
"""
from datetime import datetime, timezone
from typing import Dict, List
from app.repositories.checkin_repository import CheckInRepository
from app.repositories.member_repository import MemberRepository
from app.repositories.subscription_repository import SubscriptionRepository
from app.schemas.Checkin_Schema import CheckInCreate, CheckInResponse
from app.models.checkIn import CheckIn
from app.exceptions.errors import NotFoundError, BadRequestError


class CheckInService:
    """Service for CheckIn business logic"""

    def __init__(self):
        self.checkin_repo = CheckInRepository()
        self.member_repo = MemberRepository()
        self.subscription_repo = SubscriptionRepository()

    def check_in_member(self, member_id: int) -> Dict:

        # Check member exists
        member = self.member_repo.get_by_id(member_id)
        if not member:
            raise NotFoundError("Member not found")

        now = datetime.now(timezone.utc)

        # Get active subscription
        subscription = self.subscription_repo.get_active_by_member(member_id)

        if not subscription:
            # Log rejected check-in
            self._log_checkin(member_id, "rejected", "No active subscription")
            raise NotFoundError("No active subscription found")

        # Check if expired by date
        if now > subscription.end_date:
            subscription.status = "expired"
            self.subscription_repo.update(subscription)
            self._log_checkin(member_id, "rejected", "Subscription expired")
            raise BadRequestError("Subscription expired")

        # Auto-unfreeze if freeze period ended
        if (subscription.status == "frozen" and
                subscription.frozen_until and
                now >= subscription.frozen_until):
            subscription.status = "active"
            subscription.frozen_until = None
            subscription = self.subscription_repo.update(subscription)

        # Check if still frozen
        if (subscription.status == "frozen" and
                subscription.frozen_until and
                now < subscription.frozen_until):
            self._log_checkin(member_id, "rejected", "Subscription is frozen")
            raise BadRequestError("Subscription is frozen")

        # Check if has debt
        if subscription.status == "debt":
            self._log_checkin(member_id, "rejected", "Subscription has debt")
            raise BadRequestError("Subscription has debt")

        # Check remaining entries
        if subscription.remaining_entries is not None:
            if subscription.remaining_entries <= 0:
                subscription.status = "expired"
                self.subscription_repo.update(subscription)
                self._log_checkin(member_id, "rejected", "No remaining entries")
                raise BadRequestError("No remaining entries")

            # Use one entry
            subscription.remaining_entries -= 1
            if subscription.remaining_entries == 0:
                subscription.status = "expired"

            subscription = self.subscription_repo.update(subscription)

        # Log approved check-in
        checkin = self._log_checkin(member_id, "approved", None)

        return {
            "approved": True,
            "checkin_id": checkin.id,
            "subscription_id": subscription.id,
            "status": subscription.status,
            "remaining_entries": subscription.remaining_entries
        }

    def get_member_checkins(self, member_id: int) -> List[Dict]:
        """Get all check-ins for a member"""
        checkins = self.checkin_repo.get_by_member(member_id)
        return [CheckInResponse.model_validate(c).model_dump() for c in checkins]

    def get_checkin(self, checkin_id: int) -> Dict:
        """Get check-in by ID"""
        checkin = self.checkin_repo.get_by_id(checkin_id)
        if not checkin:
            raise NotFoundError("Check-in not found")

        return CheckInResponse.model_validate(checkin).model_dump()

    def _log_checkin(self, member_id: int, result: str, reason: str = None) -> CheckIn:

        checkin = CheckIn(
            member_id=member_id,
            result=result,
            reason=reason
        )

        return self.checkin_repo.create(checkin)