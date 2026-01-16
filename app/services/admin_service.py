# app/services/admin_service.py
"""
Business logic for Admin operations
"""
from typing import Dict, List
from app.repositories.admin_repository import AdminRepository
from app.schemas.admin_schema import AdminCreate, AdminUpdate, AdminResponse
from app.models.admin import Admin
from app.exceptions.errors import NotFoundError, ConflictError


class AdminService:
    """Service for Admin business logic"""

    def __init__(self):
        self.admin_repo = AdminRepository()

    def create_admin(self, data: AdminCreate) -> Dict:
        # Check for duplicates
        if self.admin_repo.email_exists(data.email):
            raise ConflictError("Email already exists")

        if self.admin_repo.id_number_exists(data.id_number):
            raise ConflictError("ID number already exists")

        # Create admin
        admin = Admin(
            full_name=data.full_name,
            email=data.email,
            phone=data.phone,
            id_number=data.id_number,
            role=data.role
        )

        # Set password (hashed)
        admin.set_password(data.password)

        # Save to database
        admin = self.admin_repo.create(admin)

        return AdminResponse.model_validate(admin).model_dump()

    def get_admin(self, admin_id: int) -> Dict:
        admin = self.admin_repo.get_by_id(admin_id)
        if not admin:
            raise NotFoundError("Admin not found")

        return AdminResponse.model_validate(admin).model_dump()

    def update_admin(self, admin_id: int, data: AdminUpdate) -> Dict:
        admin = self.admin_repo.get_by_id(admin_id)
        if not admin:
            raise NotFoundError("Admin not found")

        # Check email uniqueness (if changing)
        if data.email and data.email != admin.email:
            if self.admin_repo.email_exists(data.email, exclude_id=admin_id):
                raise ConflictError("Email already exists")

        # Update fields (only if provided)
        if data.full_name:
            admin.full_name = data.full_name
        if data.email:
            admin.email = data.email
        if data.phone:
            admin.phone = data.phone
        if data.role:
            admin.role = data.role

        admin = self.admin_repo.update(admin)

        return AdminResponse.model_validate(admin).model_dump()

    def delete_admin(self, admin_id: int) -> None:
        admin = self.admin_repo.get_by_id(admin_id)
        if not admin:
            raise NotFoundError("Admin not found")

        self.admin_repo.delete(admin)

    def get_all_admins(self, skip: int = 0, limit: int = 20) -> Dict:
        admins = self.admin_repo.get_all(skip=skip, limit=limit)
        total = self.admin_repo.count()

        return {
            "total": total,
            "page": (skip // limit) + 1,
            "per_page": limit,
            "admins": [AdminResponse.model_validate(a).model_dump() for a in admins],
        }

    def get_by_role(self, role: str, skip: int = 0, limit: int = 20) -> List[Dict]:
        admins = self.admin_repo.get_by_role(role, skip=skip, limit=limit)
        return [AdminResponse.model_validate(a).model_dump() for a in admins]

    def get_super_admins(self, skip: int = 0, limit: int = 20) -> List[Dict]:
        admins = self.admin_repo.get_super_admins(skip=skip, limit=limit)
        return [AdminResponse.model_validate(a).model_dump() for a in admins]

    def get_receptionists(self, skip: int = 0, limit: int = 20) -> List[Dict]:
        admins = self.admin_repo.get_receptionists(skip=skip, limit=limit)
        return [AdminResponse.model_validate(a).model_dump() for a in admins]

    def change_password(self, admin_id: int, new_password: str) -> Dict:
        admin = self.admin_repo.get_by_id(admin_id)
        if not admin:
            raise NotFoundError("Admin not found")

        admin.set_password(new_password)
        admin = self.admin_repo.update(admin)

        return AdminResponse.model_validate(admin).model_dump()
