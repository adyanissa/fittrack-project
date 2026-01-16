# app/services/subscription_service.py
"""
Business logic for Subscription operations
"""
from datetime import datetime, timedelta, timezone
from typing import Dict, List
from app.repositories.subscription_repository import SubscriptionRepository
from app.repositories.member_repository import MemberRepository
from app.repositories.plan_repository import PlanRepository
from app.schemas.Subscription_Schema import SubscriptionCreate ,SubscriptionUpdate,SubscriptionResponse
from app.models.subscriptions import Subscription
from app.exceptions.errors import NotFoundError, BadRequestError


class SubscriptionService:
    """Service for Subscription business logic"""

    def __init__(self):
        self.subscription_repo = SubscriptionRepository()
        self.member_repo = MemberRepository()
        self.plan_repo = PlanRepository()

    def assign_subscription(self, member_id: int, plan_id: int) -> Dict:
        """
        Assign a subscription plan to a member

        Args:
            member_id: Member ID
            plan_id: Plan ID

        Returns:
            Created subscription data

        Raises:
            NotFoundError: If member or plan not found
            BadRequestError: If plan has invalid data
        """
        # Check member exists
        member = self.member_repo.get_by_id(member_id)
        if not member:
            raise NotFoundError("Member not found")

        # Check plan exists
        plan = self.plan_repo.get_by_id(plan_id)
        if not plan:
            raise NotFoundError("Plan not found")

        # Calculate dates
        now = datetime.now(timezone.utc)
        start_date = now
        end_date = self.compute_end_date(plan, start_date)

        # Calculate remaining entries
        remaining_entries = None
        if plan.max_entries is not None:
            if plan.max_entries < 0:
                raise BadRequestError("Invalid plan max_entries")
            remaining_entries = plan.max_entries

        # Create subscription
        subscription = Subscription(
            member_id=member.id,
            plan_id=plan.id,
            status="active",
            start_date=start_date,
            end_date=end_date,
            remaining_entries=remaining_entries
        )

        subscription = self.subscription_repo.create(subscription)


        return SubscriptionResponse.model_validate(subscription).model_dump()

    def freeze_subscription(self, subscription_id: int, frozen_until: datetime) -> Dict:
        """
        Freeze a subscription until a specific date

        Args:
            subscription_id: Subscription ID
            frozen_until: Date until subscription is frozen

        Returns:
            Updated subscription data

        Raises:
            NotFoundError: If subscription not found
            BadRequestError: If frozen_until is invalid or subscription expired
        """
        subscription = self.subscription_repo.get_by_id(subscription_id)
        if not subscription:
            raise NotFoundError("Subscription not found")

        now = datetime.utcnow()

        # Validate frozen_until
        if frozen_until <= now:
            raise BadRequestError("frozen_until must be in the future")

        # Check if expired
        if now > subscription.end_date:
            subscription.status = "expired"
            self.subscription_repo.update(subscription)
            raise BadRequestError("Subscription expired")

        # Freeze subscription
        subscription.status = "frozen"
        subscription.frozen_until = frozen_until
        subscription = self.subscription_repo.update(subscription)

        return SubscriptionResponse.model_validate(subscription).model_dump()

    def unfreeze_subscription(self, subscription_id: int) -> Dict:
        """
        Unfreeze a subscription

        Args:
            subscription_id: Subscription ID

        Returns:
            Updated subscription data

        Raises:
            NotFoundError: If subscription not found
            BadRequestError: If subscription expired
        """
        subscription = self.subscription_repo.get_by_id(subscription_id)
        if not subscription:
            raise NotFoundError("Subscription not found")

        now = datetime.now(timezone.utc)

        # Check if expired
        if now > subscription.end_date:
            subscription.status = "expired"
            self.subscription_repo.update(subscription)
            raise BadRequestError("Subscription expired")

        # Unfreeze subscription
        subscription.status = "active"
        subscription.frozen_until = None
        subscription = self.subscription_repo.update(subscription)

        return SubscriptionResponse.model_validate(subscription).model_dump()


    def get_subscription_status(self, member_id: int) -> Dict:
        """
        Get subscription status for a member with auto-updates

        Args:
            member_id: Member ID

        Returns:
            Detailed subscription status

        Raises:
            NotFoundError: If member or subscription not found
        """
        member = self.member_repo.get_by_id(member_id)
        if not member:
            raise NotFoundError("Member not found")

        # Get latest subscription
        subscriptions = self.subscription_repo.get_by_member(member_id, limit=1)
        if not subscriptions:
            raise NotFoundError("No subscription found")

        subscription = subscriptions[0]
        now = datetime.utcnow()

        # Auto-expire if needed
        if now > subscription.end_date and subscription.status != "expired":
            subscription.status = "expired"
            subscription = self.subscription_repo.update(subscription)

        # Auto-unfreeze if needed
        if (subscription.status == "frozen" and
                subscription.frozen_until and
                now >= subscription.frozen_until):
            subscription.status = "active"
            subscription.frozen_until = None
            subscription = self.subscription_repo.update(subscription)

        return {
            "status": subscription.status,
            "subscription_id": subscription.id,
            "plan_id": subscription.plan_id,
            "start_date": subscription.start_date.isoformat(),
            "end_date": subscription.end_date.isoformat(),
            "remaining_entries": subscription.remaining_entries,
            "frozen_until": subscription.frozen_until.isoformat() if subscription.frozen_until else None,
            "is_expired_now": now > subscription.end_date,
            "is_frozen_now": bool(
                subscription.status == "frozen" and
                subscription.frozen_until and
                now < subscription.frozen_until
            )
        }

    def get_subscription(self, subscription_id: int) -> Dict:
        """Get subscription by ID"""
        subscription = self.subscription_repo.get_by_id(subscription_id)
        if not subscription:
            raise NotFoundError("Subscription not found")

        return SubscriptionResponse.model_validate(subscription).model_dump()

    def get_member_subscriptions(self, member_id: int) -> List[Dict]:
        """Get all subscriptions for a member"""
        subscriptions = self.subscription_repo.get_by_member(member_id)
        return [SubscriptionResponse.model_validate(s).model_dump() for s in subscriptions]



    def use_entry(self, subscription_id: int) -> Dict:
        """
        Use one entry from subscription (called by check-in)

        Args:
            subscription_id: Subscription ID

        Returns:
            Updated subscription data

        Raises:
            NotFoundError: If subscription not found
            BadRequestError: If no entries remaining
        """
        subscription = self.subscription_repo.get_by_id(subscription_id)
        if not subscription:
            raise NotFoundError("Subscription not found")

        if subscription.remaining_entries is None:
            # Unlimited entries
            return SubscriptionResponse.model_validate(subscription).model_dump()

        if subscription.remaining_entries <= 0:
            raise BadRequestError("No remaining entries")

        subscription.remaining_entries -= 1
        if subscription.remaining_entries == 0:
            subscription.status = "expired"

        subscription = self.subscription_repo.update(subscription)

        return SubscriptionResponse.model_validate(subscription).model_dump()

    def compute_end_date(self, plan, start_date: datetime) -> datetime:
        """
        Internal method to compute end date based on plan

        Args:
            plan: Plan object
            start_date: Subscription start date

        Returns:
            Calculated end date
        """
        if plan.valid_days is not None:
            return start_date + timedelta(days=int(plan.valid_days))

        # Fallback for entry-based plans
        return start_date + timedelta(days=90)