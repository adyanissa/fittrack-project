# app/repositories/admin_repository.py
"""
Repository for Admin entity
"""
from typing import List, Optional
from app.repositories.base_repository import BaseRepository
from app.models.admin import Admin
from app import db


class AdminRepository(BaseRepository):
    """Repository for Admin operations"""

    def __init__(self):
        super().__init__(Admin)

    def get_by_email(self, email: str) -> Optional[Admin]:
        """Get admin by email"""
        return db.session.query(Admin).filter_by(email=email).first()

    def get_by_id_number(self, id_number: str) -> Optional[Admin]:
        """Get admin by ID number"""
        return db.session.query(Admin).filter_by(id_number=id_number).first()

    def get_by_role(self, role: str, skip: int = 0, limit: int = 100) -> List[Admin]:
        """Get admins by role"""
        return db.session.query(Admin).filter_by(role=role).offset(skip).limit(limit).all()

    def get_super_admins(self, skip: int = 0, limit: int = 100) -> List[Admin]:
        """Get all super admins"""
        return self.get_by_role("super_admin", skip, limit)

    def get_receptionists(self, skip: int = 0, limit: int = 100) -> List[Admin]:
        """Get all receptionists"""
        return self.get_by_role("receptionist", skip, limit)

    def email_exists(self, email: str, exclude_id: Optional[int] = None) -> bool:
        """Check if email already exists"""
        query = db.session.query(Admin).filter_by(email=email)
        if exclude_id:
            query = query.filter(Admin.id != exclude_id)
        return db.session.query(query.exists()).scalar()

    def id_number_exists(self, id_number: str, exclude_id: Optional[int] = None) -> bool:
        """Check if ID number already exists"""
        query = db.session.query(Admin).filter_by(id_number=id_number)
        if exclude_id:
            query = query.filter(Admin.id != exclude_id)
        return db.session.query(query.exists()).scalar()