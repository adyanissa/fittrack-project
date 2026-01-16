# app/repositories/enrollment_repository.py
"""
Repository for Enrollment entity
"""
from typing import List, Optional
from app.repositories.base_repository import BaseRepository
from app.models.enrollment import Enrollment
from app import db


class EnrollmentRepository(BaseRepository):
    """Repository for Enrollment operations"""

    def __init__(self):
        super().__init__(Enrollment)

    def get_by_class_session(self, class_session_id: int) -> List[Enrollment]:
        """Get all enrollments for a class session"""
        return db.session.query(Enrollment).filter_by(
            class_session_id=class_session_id
        ).order_by(Enrollment.created_at.asc()).all()

    def get_by_member(self, member_id: int) -> List[Enrollment]:
        """Get all enrollments for a member"""
        return db.session.query(Enrollment).filter_by(
            member_id=member_id
        ).all()

    def get_by_class_and_member(self, class_id: int, member_id: int) -> Optional[Enrollment]:
        """Get enrollment for specific class and member"""
        return db.session.query(Enrollment).filter_by(
            class_session_id=class_id,
            member_id=member_id
        ).order_by(Enrollment.created_at.desc()).first()

    def count_enrolled(self, class_session_id: int) -> int:
        """Count enrolled members in a class"""
        return db.session.query(Enrollment).filter_by(
            class_session_id=class_session_id,
            status="enrolled"
        ).count()

    def get_first_waiting(self, class_session_id: int) -> Optional[Enrollment]:
        """Get first person in waitlist"""
        return db.session.query(Enrollment).filter_by(
            class_session_id=class_session_id,
            status="waiting"
        ).order_by(Enrollment.created_at.asc()).first()

    def get_by_status(self, class_session_id: int, status: str) -> List[Enrollment]:
        """Get enrollments by status"""
        return db.session.query(Enrollment).filter_by(
            class_session_id=class_session_id,
            status=status
        ).order_by(Enrollment.created_at.asc()).all()