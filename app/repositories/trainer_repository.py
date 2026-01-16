# app/repositories/trainer_repository.py
"""
Repository for Trainer entity
"""
from typing import List, Optional
from app.repositories.base_repository import BaseRepository
from app.models.trainer import Trainer
from app import db


class TrainerRepository(BaseRepository):
    """Repository for Trainer operations"""

    def __init__(self):
        super().__init__(Trainer)

    def get_active_trainers(self, skip: int = 0, limit: int = 100) -> List[Trainer]:
        """Get all active trainers"""
        return db.session.query(Trainer).filter_by(is_active=True).offset(skip).limit(limit).all()

    def get_by_specialization(self, specialization: str, skip: int = 0, limit: int = 100) -> List[Trainer]:
        """Get trainers by specialization"""
        return db.session.query(Trainer).filter(
            Trainer.specialization.contains(specialization)
        ).offset(skip).limit(limit).all()

    def get_by_email(self, email: str) -> Optional[Trainer]:
        """Get trainer by email"""
        return db.session.query(Trainer).filter_by(email=email).first()

    def get_by_id_number(self, id_number: str) -> Optional[Trainer]:
        """Get trainer by ID number"""
        return db.session.query(Trainer).filter_by(id_number=id_number).first()

    def email_exists(self, email: str, exclude_id: Optional[int] = None) -> bool:
        """Check if email already exists"""
        query = db.session.query(Trainer).filter_by(email=email)
        if exclude_id:
            query = query.filter(Trainer.id != exclude_id)
        return db.session.query(query.exists()).scalar()

    def id_number_exists(self, id_number: str, exclude_id: Optional[int] = None) -> bool:
        """Check if ID number already exists"""
        query = db.session.query(Trainer).filter_by(id_number=id_number)
        if exclude_id:
            query = query.filter(Trainer.id != exclude_id)
        return db.session.query(query.exists()).scalar()