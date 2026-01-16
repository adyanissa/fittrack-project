# app/models/member.py
from app import db
from app.models.person import Person


class Member(Person):
    __tablename__ = "members"

    id = db.Column(db.Integer, db.ForeignKey("persons.id"), primary_key=True)

    _status = db.Column("status", db.String(20), default="pending", nullable=False)
    _membership_start = db.Column("membership_start", db.DateTime, nullable=True)

    subscriptions = db.relationship(
        "Subscription",
        back_populates="member",
        cascade="all, delete-orphan",
        lazy=True,
    )

    __mapper_args__ = {"polymorphic_identity": "member"}

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        allowed = {"pending", "active", "frozen", "expired"}
        if value not in allowed:
            raise ValueError("Invalid member status")
        self._status = value

    @property
    def membership_start(self):
        return self._membership_start

    @membership_start.setter
    def membership_start(self, value):
        self._membership_start = value
