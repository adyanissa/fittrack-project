# app/repositories/class_session_repository.py
"""
Repository for ClassSession entity
"""
from typing import List
from datetime import datetime
from app.repositories.base_repository import BaseRepository
from app.models.classSession import ClassSession
from app import db


class ClassSessionRepository(BaseRepository):
    """Repository for ClassSession operations"""

    def __init__(self):
        super().__init__(ClassSession)

    def get_by_trainer(self, trainer_id: int, skip: int = 0, limit: int = 100) -> List[ClassSession]:
        """Get all class sessions for a trainer"""
        return db.session.query(ClassSession).filter_by(
            trainer_id=trainer_id
        ).offset(skip).limit(limit).all()

    def get_by_status(self, status: str, skip: int = 0, limit: int = 100) -> List[ClassSession]:
        """Get class sessions by status"""
        return db.session.query(ClassSession).filter_by(
            status=status
        ).offset(skip).limit(limit).all()

    def get_upcoming(self, skip: int = 0, limit: int = 100) -> List[ClassSession]:
        """Get upcoming scheduled classes"""
        return db.session.query(ClassSession).filter(
            ClassSession.status == "scheduled",
            ClassSession.starts_at >= datetime.utcnow()
        ).order_by(ClassSession.starts_at.asc()).offset(skip).limit(limit).all()