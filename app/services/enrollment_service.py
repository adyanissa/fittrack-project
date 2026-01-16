# app/services/enrollment_service.py
"""
Business logic for Enrollment operations with waitlist management
"""
from datetime import datetime, timezone
from typing import Dict, List
from sqlalchemy.exc import IntegrityError
from app.repositories.enrollment_repository import EnrollmentRepository
from app.repositories.class_session_repository import ClassSessionRepository
from app.repositories.member_repository import MemberRepository
from app.schemas.enrollment_schema import EnrollmentCreate, EnrollmentResponse
from app.models.enrollment import Enrollment
from app.exceptions.errors import NotFoundError, BadRequestError, ConflictError
from app import db


class EnrollmentService:
    """Service for Enrollment business logic with waitlist management"""

    def __init__(self):
        self.enrollment_repo = EnrollmentRepository()
        self.class_session_repo = ClassSessionRepository()
        self.member_repo = MemberRepository()

    def enroll_member(self, data: EnrollmentCreate) -> Dict:

        # Check class session exists
        class_session = self.class_session_repo.get_by_id(data.class_session_id)
        if not class_session:
            raise NotFoundError("Class session not found")

        # Check member exists
        member = self.member_repo.get_by_id(data.member_id)
        if not member:
            raise NotFoundError("Member not found")

        # Count current enrolled members
        enrolled_count = self.enrollment_repo.count_enrolled(data.class_session_id)

        # Determine status based on capacity
        status = "enrolled" if enrolled_count < class_session.capacity else "waiting"

        # Create enrollment
        enrollment = Enrollment(
            class_session_id=data.class_session_id,
            member_id=data.member_id,
            status=status
        )

        try:
            enrollment = self.enrollment_repo.create(enrollment)
        except IntegrityError:
            db.session.rollback()
            raise ConflictError("Member already enrolled in this class")

        return EnrollmentResponse.model_validate(enrollment).model_dump()

    def cancel_enrollment(self, enrollment_id: int, reason: str = None) -> Dict:

        enrollment = self.enrollment_repo.get_by_id(enrollment_id)
        if not enrollment:
            raise NotFoundError("Enrollment not found")

        if enrollment.status == "cancelled":
            raise BadRequestError("Enrollment already cancelled")

        # Cancel the enrollment
        enrollment.status = "cancelled"
        enrollment.canceled_at = datetime.now(timezone.utc)
        enrollment.cancel_reason = reason
        enrollment = self.enrollment_repo.update(enrollment)

        # Promote first person from waitlist
        self._promote_from_waitlist(enrollment.class_session_id)

        return EnrollmentResponse.model_validate(enrollment).model_dump()

    def cancel_enrollment_for_member(self, class_id: int, member_id: int, reason: str = None) -> Dict:

        enrollment = self.enrollment_repo.get_by_class_and_member(class_id, member_id)
        if not enrollment:
            raise NotFoundError("Enrollment not found for this member")

        return self.cancel_enrollment(enrollment.id, reason)

    def get_class_participants(self, class_id: int) -> Dict:

        class_session = self.class_session_repo.get_by_id(class_id)
        if not class_session:
            raise NotFoundError("Class session not found")

        enrollments = self.enrollment_repo.get_by_class_session(class_id)

        # Separate enrolled and waiting
        participants = [

           EnrollmentResponse.model_validate(e).model_dump()
            for e in enrollments if e.status == "enrolled"
        ]

        waitlist = [
            EnrollmentResponse.model_validate(e).model_dump()
            for e in enrollments if e.status == "waiting"
        ]

        return {
            "class_session_id": class_id,
            "capacity": class_session.capacity,
            "enrolled_count": len(participants),
            "waitlist_count": len(waitlist),
            "participants": participants,
            "waitlist": waitlist
        }

    def _promote_from_waitlist(self, class_session_id: int) -> None:

        waiting = self.enrollment_repo.get_first_waiting(class_session_id)
        if waiting:
            waiting.status = "enrolled"
            self.enrollment_repo.update(waiting)