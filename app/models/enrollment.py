# app/models/enrollment.py
from datetime import datetime, timezone
from app import db


class Enrollment(db.Model):
    __tablename__ = "enrollments"

    __table_args__ = (
        db.UniqueConstraint("class_session_id", "member_id", name="uq_enrollment_class_member"),
    )

    id = db.Column(db.Integer, primary_key=True)

    class_session_id = db.Column(db.Integer, db.ForeignKey("class_sessions.id"), nullable=False, index=True)
    member_id = db.Column(db.Integer, db.ForeignKey("members.id"), nullable=False, index=True)

    _status = db.Column("status", db.String(30), nullable=False, default="enrolled")

    created_at = db.Column(db.DateTime(timezone=True),
                           default=lambda: datetime.now(timezone.utc),
                           nullable=False)
    canceled_at = db.Column(db.DateTime, nullable=True)

    _cancel_reason = db.Column("cancel_reason", db.String(200), nullable=True)

    class_session = db.relationship("ClassSession", back_populates="enrollments")
    member = db.relationship("Member",backref=db.backref("enrollments", lazy=True, cascade="all, delete-orphan")
    )

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        allowed = {"enrolled", "waiting", "cancelled"}
        if value not in allowed:
            raise ValueError("Invalid enrollment status")
        self._status = value

    @property
    def cancel_reason(self):
        return self._cancel_reason

    @cancel_reason.setter
    def cancel_reason(self, value):
        self._cancel_reason = None if value is None else str(value).strip()
