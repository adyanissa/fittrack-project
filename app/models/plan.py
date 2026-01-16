# app/models/plan.py
from app import db


class Plan(db.Model):
    __tablename__ = "plans"

    id = db.Column(db.Integer, primary_key=True)

    _name = db.Column("name", db.String(80), nullable=False)
    _type = db.Column("type", db.String(30), nullable=False)  # monthly / punch_card / pt_package ...
    _price = db.Column("price", db.Float, nullable=False)
    _valid_days = db.Column("valid_days", db.Integer, nullable=True)
    _max_entries = db.Column("max_entries", db.Integer, nullable=True)

    subscriptions = db.relationship(
        "Subscription",
        back_populates="plan",
        cascade="all, delete-orphan",
    )

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = (value or "").strip()

    @property
    def type(self):
        return self._type

    @type.setter
    def type(self, value):
        self._type = (value or "").strip()

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value is None or float(value) < 0:
            raise ValueError("Price cannot be negative")
        self._price = float(value)

    @property
    def valid_days(self):
        return self._valid_days

    @valid_days.setter
    def valid_days(self, value):
        self._valid_days = None if value is None else int(value)

    @property
    def max_entries(self):
        return self._max_entries

    @max_entries.setter
    def max_entries(self, value):
        self._max_entries = None if value is None else int(value)
