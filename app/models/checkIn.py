# app/models/checkin.py
from datetime import datetime, timezone
from app import db


class CheckIn(db.Model):
    __tablename__ = "checkins"

    id = db.Column(db.Integer, primary_key=True)

    member_id = db.Column(db.Integer, db.ForeignKey("members.id"), nullable=False, index=True)
    created_at = db.Column(db.DateTime(timezone=True),
                           default=lambda: datetime.now(timezone.utc),
                           nullable=False)

    _result = db.Column("result", db.String(30), nullable=False)  # approved / rejected
    _reason = db.Column("reason", db.String(200), nullable=True)

    member = db.relationship("Member",backref=db.backref("checkins", lazy=True, cascade="all, delete-orphan")
    )

    @property
    def result(self):
        return self._result

    @result.setter
    def result(self, value):
        allowed = {"approved", "rejected"}
        if value not in allowed:
            raise ValueError("Invalid checkin result")
        self._result = value

    @property
    def reason(self):
        return self._reason

    @reason.setter
    def reason(self, value):
        self._reason = None if value is None else str(value).strip()
