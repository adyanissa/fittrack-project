# app/models/payment.py
from app import db


class Payment(db.Model):
    __tablename__ = "payments"

    id = db.Column(db.Integer, primary_key=True)

    subscription_id = db.Column(db.Integer, db.ForeignKey("subscriptions.id"), nullable=False, index=True)

    _amount = db.Column("amount", db.Float, nullable=False)
    _status = db.Column("status", db.String(30), nullable=False, default="pending")
    _paid_at = db.Column("paid_at", db.DateTime, nullable=True)
    _reference = db.Column("reference", db.String(120), nullable=True)

    subscription = db.relationship("Subscription", back_populates="payments")

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        if value is None or float(value) < 0:
            raise ValueError("Amount cannot be negative")
        self._amount = float(value)

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        allowed = {"pending", "paid", "cancelled"}
        if value not in allowed:
            raise ValueError("Invalid payment status")
        self._status = value

    @property
    def paid_at(self):
        return self._paid_at

    @paid_at.setter
    def paid_at(self, value):
        self._paid_at = value

    @property
    def reference(self):
        return self._reference

    @reference.setter
    def reference(self, value):
        self._reference = None if value is None else str(value).strip()
