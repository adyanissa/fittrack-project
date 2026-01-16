# app/services/class_session_service.py
"""
Business logic for ClassSession operations
"""
from typing import Dict, List

from app.repositories.class_session_repository import ClassSessionRepository
from app.repositories.trainer_repository import TrainerRepository
from app.repositories.enrollment_repository import EnrollmentRepository


from app.schemas.ClassSession_Schema import (
    ClassSessionCreate,
    ClassSessionUpdate,
    ClassSessionResponse,
    ClassSessionWithEnrollmentResponse
)

from app.models.classSession import ClassSession
from app.exceptions.errors import NotFoundError, BadRequestError


class ClassSessionService:
    """Service for ClassSession business logic"""

    def __init__(self):
        self.class_session_repo = ClassSessionRepository()
        self.trainer_repo = TrainerRepository()
        self.enrollment_repo = EnrollmentRepository()

    def create_class_session(self, data: ClassSessionCreate) -> Dict:
        trainer = self.trainer_repo.get_by_id(data.trainer_id)
        if not trainer:
            raise NotFoundError("Trainer not found")

        class_session = ClassSession(
            title=data.title,
            starts_at=data.starts_at,
            capacity=data.capacity,
            trainer_id=data.trainer_id,
            status="scheduled"
        )

        class_session = self.class_session_repo.create(class_session)

        return ClassSessionResponse.model_validate(class_session).model_dump()

    def get_class_session(self, class_id: int) -> Dict:
        class_session = self.class_session_repo.get_by_id(class_id)
        if not class_session:
            raise NotFoundError("Class session not found")

        return ClassSessionResponse.model_validate(class_session).model_dump()

    def get_class_with_enrollment(self, class_id: int) -> Dict:
        class_session = self.class_session_repo.get_by_id(class_id)
        if not class_session:
            raise NotFoundError("Class session not found")

        enrolled_count = self.enrollment_repo.count_enrolled(class_id)
        available_spots = max(0, class_session.capacity - enrolled_count)

        base = ClassSessionResponse.model_validate(class_session).model_dump()
        return {
            **base,
            "enrolled_count": enrolled_count,
            "available_spots": available_spots
        }

    def list_class_sessions(self, skip: int = 0, limit: int = 100) -> Dict:
        classes = self.class_session_repo.get_all(skip=skip, limit=limit)
        total = self.class_session_repo.count()

        return {
            "total": total,
            "page": (skip // limit) + 1,
            "per_page": limit,
            "classes": [ClassSessionResponse.model_validate(c).model_dump() for c in classes]
        }

    def get_upcoming_classes(self, skip: int = 0, limit: int = 20) -> List[Dict]:
        classes = self.class_session_repo.get_upcoming(skip=skip, limit=limit)
        return [ClassSessionResponse.model_validate(c).model_dump() for c in classes]

    def get_trainer_classes(self, trainer_id: int, skip: int = 0, limit: int = 20) -> List[Dict]:
        classes = self.class_session_repo.get_by_trainer(trainer_id, skip=skip, limit=limit)
        return [ClassSessionResponse.model_validate(c).model_dump() for c in classes]

    def update_class_session(self, class_id: int, data: ClassSessionUpdate) -> Dict:
        class_session = self.class_session_repo.get_by_id(class_id)
        if not class_session:
            raise NotFoundError("Class session not found")


        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(class_session, key, value)

        class_session = self.class_session_repo.update(class_session)

        return ClassSessionResponse.model_validate(class_session).model_dump()

    def cancel_class_session(self, class_id: int) -> Dict:
        class_session = self.class_session_repo.get_by_id(class_id)
        if not class_session:
            raise NotFoundError("Class session not found")

        class_session.status = "cancelled"
        class_session = self.class_session_repo.update(class_session)

        return ClassSessionResponse.model_validate(class_session).model_dump()

    def delete_class_session(self, class_id: int) -> None:
        class_session = self.class_session_repo.get_by_id(class_id)
        if not class_session:
            raise NotFoundError("Class session not found")

        enrolled_count = self.enrollment_repo.count_enrolled(class_id)
        if enrolled_count > 0:
            raise BadRequestError("Cannot delete class with enrollments")

        self.class_session_repo.delete(class_session)
