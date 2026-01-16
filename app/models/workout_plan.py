# app/models/workout_plan.py
from datetime import datetime, timezone
from app import db


class WorkoutPlan(db.Model):
    __tablename__ = "workout_plans"

    id = db.Column(db.Integer, primary_key=True)

    member_id = db.Column(db.Integer, db.ForeignKey("members.id"), nullable=False, index=True)
    trainer_id = db.Column(db.Integer, db.ForeignKey("trainers.id"), nullable=False, index=True)

    _title = db.Column("title", db.String(120), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True),default=lambda: datetime.now(timezone.utc),nullable=False
    )
    _is_active = db.Column("is_active", db.Boolean, default=True, nullable=False)

    member = db.relationship("Member",backref=db.backref("workout_plans", lazy=True, cascade="all, delete-orphan")
    )
    trainer = db.relationship("Trainer", backref=db.backref("created_workout_plans", lazy=True))

    items = db.relationship("WorkoutItem", back_populates="plan", cascade="all, delete-orphan")

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = (value or "").strip()

    @property
    def is_active(self):
        return self._is_active

    @is_active.setter
    def is_active(self, value):
        self._is_active = bool(value)
