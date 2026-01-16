# app/repositories/base_repository.py
"""
Base repository with generic CRUD operations
"""
from typing import List, Optional
from app import db


class BaseRepository:
    """Base repository class with common CRUD operations"""

    def __init__(self, model):
        """Initialize with model class"""
        self.model = model

    def create(self, obj):
        """Create a new record"""
        db.session.add(obj)
        db.session.commit()
        db.session.refresh(obj)
        return obj

    def get_by_id(self, id: int):
        """Get record by ID"""
        return db.session.get(self.model, id)

    def get_all(self, skip: int = 0, limit: int = 100):
        """Get all records with pagination"""
        return db.session.query(self.model).offset(skip).limit(limit).all()

    def update(self, obj):
        """Update existing record"""
        db.session.commit()
        db.session.refresh(obj)
        return obj

    def delete(self, obj):
        """Delete a record"""
        db.session.delete(obj)
        db.session.commit()

    def count(self) -> int:
        """Count total records"""
        return db.session.query(self.model).count()

    def exists(self, id: int) -> bool:
        """Check if record exists"""
        return db.session.query(
            db.session.query(self.model).filter_by(id=id).exists()
        ).scalar()