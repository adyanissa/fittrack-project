# app/services/member_service.py
"""
Business logic for Member operations
"""
from typing import Dict, List, Optional
from app.repositories.member_repository import MemberRepository
from app.schemas.member_schema import MemberCreate, MemberUpdate, MemberResponse
from app.models.member import Member
from app.exceptions.errors import NotFoundError, ConflictError, BadRequestError
from app import db


class MemberService:
    """Service for Member business logic"""

    def __init__(self):
        self.repo = MemberRepository()

    def create_member(self, data: MemberCreate) -> Dict:

        # Check for duplicates
        if self.repo.email_exists(data.email):
            raise ConflictError("Email already exists")

        if self.repo.id_number_exists(data.id_number):
            raise ConflictError("ID number already exists")

        # Create member
        member = Member(
            full_name=data.full_name,
            email=data.email,
            phone=data.phone,
            id_number=data.id_number,
            status="pending"  # Default status
        )

        # Set password (hashed)
        member.set_password(data.password)

        # Save to database
        member = self.repo.create(member)

        # Return as dict

        return MemberResponse.model_validate(member).model_dump()

    def get_member(self, member_id: int) -> Dict:

        member = self.repo.get_by_id(member_id)
        if not member:
            raise NotFoundError("Member not found")

        return MemberResponse.model_validate(member).model_dump()

    def update_member(self, member_id: int, data: MemberUpdate) -> Dict:

        member = self.repo.get_by_id(member_id)
        if not member:
            raise NotFoundError("Member not found")

        # Check email uniqueness (if changing)
        if data.email and data.email != member.email:
            if self.repo.email_exists(data.email, exclude_id=member_id):
                raise ConflictError("Email already exists")

        # Update fields (only if provided)
        if data.full_name:
            member.full_name = data.full_name
        if data.email:
            member.email = data.email
        if data.phone:
            member.phone = data.phone
        if data.status:
            member.status = data.status

        # Save changes
        member = self.repo.update(member)

        return MemberResponse.model_validate(member).model_dump()

    def delete_member(self, member_id: int) -> None:
        """
        Delete a member

        Args:
            member_id: Member ID

        Raises:
            NotFoundError: If member not found
        """
        member = self.repo.get_by_id(member_id)
        if not member:
            raise NotFoundError("Member not found")

        self.repo.delete(member)

    def get_all_members(self, skip: int = 0, limit: int = 20) -> Dict:

        members = self.repo.get_all(skip=skip, limit=limit)
        total = self.repo.count()

        return {
            "total": total,
            "page": (skip // limit) + 1,
            "per_page": limit,
            "members": [MemberResponse.model_validate(m).model_dump() for m in members]

        }

    def get_active_members(self, skip: int = 0, limit: int = 20) -> List[Dict]:
        """Get all active members"""
        members = self.repo.get_active_members(skip=skip, limit=limit)
        return [MemberResponse.model_validate(m).model_dump() for m in members]

    def activate_member(self, member_id: int) -> Dict:
        """Activate a member"""
        member = self.repo.get_by_id(member_id)
        if not member:
            raise NotFoundError("Member not found")

        member.status = "active"
        member = self.repo.update(member)

        return MemberResponse.model_validate(member).model_dump()