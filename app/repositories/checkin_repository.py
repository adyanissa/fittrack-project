# app/repositories/checkin_repository.py
"""
Repository for CheckIn entity
"""
from typing import List
from datetime import datetime, timedelta
from app.repositories.base_repository import BaseRepository
from app.models.checkIn import CheckIn
from app import db


class CheckInRepository(BaseRepository):
    """Repository for CheckIn operations"""

    def __init__(self):
        super().__init__(CheckIn)

    def get_by_member(self, member_id: int, skip: int = 0, limit: int = 100) -> List[CheckIn]:
        """Get all check-ins for a member"""
        return db.session.query(CheckIn).filter_by(
            member_id=member_id
        ).order_by(CheckIn.created_at.desc()).offset(skip).limit(limit).all()

    def get_by_result(self, result: str, skip: int = 0, limit: int = 100) -> List[CheckIn]:
        """Get check-ins by result (approved/rejected)"""
        return db.session.query(CheckIn).filter_by(
            result=result
        ).order_by(CheckIn.created_at.desc()).offset(skip).limit(limit).all()

    def get_today(self, skip: int = 0, limit: int = 100) -> List[CheckIn]:
        """Get today's check-ins"""
        today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        today_end = today_start + timedelta(days=1)

        return db.session.query(CheckIn).filter(
            CheckIn.created_at >= today_start,
            CheckIn.created_at < today_end
        ).order_by(CheckIn.created_at.desc()).offset(skip).limit(limit).all()

    def count_by_member_today(self, member_id: int) -> int:
        """Count check-ins for member today"""
        today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        today_end = today_start + timedelta(days=1)

        return db.session.query(CheckIn).filter(
            CheckIn.member_id == member_id,
            CheckIn.created_at >= today_start,
            CheckIn.created_at < today_end
        ).count()