# app/models/class_session.py
from app import db


class ClassSession(db.Model):
    __tablename__ = "class_sessions"

    id = db.Column(db.Integer, primary_key=True)

    _title = db.Column("title", db.String(80), nullable=False)
    _starts_at = db.Column("starts_at", db.DateTime, nullable=False)
    _capacity = db.Column("capacity", db.Integer, nullable=False)

    trainer_id = db.Column(db.Integer, db.ForeignKey("trainers.id"), nullable=False, index=True)
    _status = db.Column("status", db.String(30), default="scheduled", nullable=False)

    trainer = db.relationship("Trainer", backref=db.backref("class_sessions", lazy=True))
    enrollments = db.relationship(
        "Enrollment",
        back_populates="class_session",
        cascade="all, delete-orphan",
        lazy=True,
    )

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = (value or "").strip()

    @property
    def starts_at(self):
        return self._starts_at

    @starts_at.setter
    def starts_at(self, value):
        self._starts_at = value

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, value):
        value = int(value)
        if value <= 0:
            raise ValueError("Capacity must be a positive integer")
        self._capacity = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        allowed = {"scheduled", "cancelled", "done"}
        if value not in allowed:
            raise ValueError("Invalid class status")
        self._status = value
