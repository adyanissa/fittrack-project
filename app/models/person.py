# app/models/person.py

from datetime import datetime, timezone
from app import db
from werkzeug.security import generate_password_hash, check_password_hash


class Person(db.Model):
    __tablename__ = "persons"

    id = db.Column(db.Integer, primary_key=True)
    type = db.Column(db.String(20), nullable=False)

    _full_name = db.Column("full_name", db.String(100), nullable=False)
    _email = db.Column("email", db.String(120), unique=True, nullable=False, index=True)
    _phone = db.Column("phone", db.String(20), nullable=False)
    _id_number = db.Column("id_number", db.String(9), unique=True, nullable=False, index=True)
    _password_hash = db.Column("password_hash", db.String(255), nullable=False)

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    updated_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    __mapper_args__ = {
        "polymorphic_identity": "person",
        "polymorphic_on": type,
    }

    @property
    def full_name(self):
        return self._full_name

    @full_name.setter
    def full_name(self, value):
        self._full_name = (value or "").strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = (value or "").strip().lower()

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        self._phone = (value or "").strip()

    @property
    def id_number(self):
        return self._id_number

    @id_number.setter
    def id_number(self, value):
        self._id_number = (value or "").strip()

    @property
    def password_hash(self):
        return self._password_hash

    @password_hash.setter
    def password_hash(self, value):
        self._password_hash = value

    #  Password methods
    def set_password(self, password):
        """Hash and set password"""
        self._password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Check if password is correct"""
        return check_password_hash(self._password_hash, password)

    def __repr__(self):
        return f"<Person {self.full_name}>"