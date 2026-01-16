# app/repositories/member_repository.py
"""
Repository for Member entity
"""
from typing import Optional, List
from app.repositories.base_repository import BaseRepository
from app.models.member import Member
from app import db


class MemberRepository(BaseRepository):
    """Repository for Member operations"""

    def __init__(self):
        super().__init__(Member)

    def get_by_email(self, email: str) -> Optional[Member]:
        """Get member by email"""
        return db.session.query(Member).filter_by(email=email).first()

    def get_by_id_number(self, id_number: str) -> Optional[Member]:
        """Get member by ID number"""
        return db.session.query(Member).filter_by(id_number=id_number).first()

    def get_by_status(self, status: str, skip: int = 0, limit: int = 100) -> List[Member]:
        """Get members by status"""
        return db.session.query(Member).filter_by(status=status).offset(skip).limit(limit).all()

    def get_active_members(self, skip: int = 0, limit: int = 100) -> List[Member]:
        """Get all active members"""
        return self.get_by_status("active", skip, limit)

    def email_exists(self, email: str, exclude_id: Optional[int] = None) -> bool:
        """Check if email already exists"""
        query = db.session.query(Member).filter_by(email=email)
        if exclude_id:
            query = query.filter(Member.id != exclude_id)
        return db.session.query(query.exists()).scalar()

    def id_number_exists(self, id_number: str, exclude_id: Optional[int] = None) -> bool:
        """Check if ID number already exists"""
        query = db.session.query(Member).filter_by(id_number=id_number)
        if exclude_id:
            query = query.filter(Member.id != exclude_id)
        return db.session.query(query.exists()).scalar()