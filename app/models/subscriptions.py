# app/models/subscription.py
from app import db


class Subscription(db.Model):
    __tablename__ = "subscriptions"

    id = db.Column(db.Integer, primary_key=True)

    member_id = db.Column(db.Integer, db.ForeignKey("members.id"), nullable=False, index=True)
    plan_id = db.Column(db.Integer, db.ForeignKey("plans.id"), nullable=False, index=True)

    _status = db.Column("status", db.String(30), nullable=False, default="active")
    _start_date = db.Column("start_date", db.DateTime, nullable=False)
    _end_date = db.Column("end_date", db.DateTime, nullable=False)

    _remaining_entries = db.Column("remaining_entries", db.Integer, nullable=True)
    _frozen_until = db.Column("frozen_until", db.DateTime, nullable=True)

    member = db.relationship("Member", back_populates="subscriptions")
    plan = db.relationship("Plan", back_populates="subscriptions")

    payments = db.relationship(
        "Payment",
        back_populates="subscription",
        cascade="all, delete-orphan",
        lazy=True,
    )

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        allowed = {"active", "expired", "frozen", "debt"}
        if value not in allowed:
            raise ValueError("Invalid subscription status")
        self._status = value

    @property
    def start_date(self):
        return self._start_date

    @start_date.setter
    def start_date(self, value):
        self._start_date = value

    @property
    def end_date(self):
        return self._end_date

    @end_date.setter
    def end_date(self, value):
        self._end_date = value

    @property
    def remaining_entries(self):
        return self._remaining_entries

    @remaining_entries.setter
    def remaining_entries(self, value):
        if value is None:
            self._remaining_entries = None
            return
        value = int(value)
        if value < 0:
            raise ValueError("Remaining entries cannot be negative")
        self._remaining_entries = value

    @property
    def frozen_until(self):
        return self._frozen_until

    @frozen_until.setter
    def frozen_until(self, value):
        self._frozen_until = value
