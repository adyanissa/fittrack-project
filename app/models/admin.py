# app/models/admin.py
"""
Admin model - inherits from Person
"""
from app.models.person import Person
from app import db


class Admin(Person):
    """Admin user model"""
    __tablename__ = "admins"

    id = db.Column(db.Integer, db.ForeignKey("persons.id"), primary_key=True)

    _role = db.Column("role", db.String(50), nullable=False)

    __mapper_args__ = {
        'polymorphic_identity': 'admin'
    }

    @property
    def role(self):
        return self._role

    @role.setter
    def role(self, value):
        allowed_roles = ["admin", "super_admin", "receptionist"]
        if value not in allowed_roles:
            raise ValueError(f"Role must be one of: {', '.join(allowed_roles)}")
        self._role = value

    def __repr__(self):
        return f"<Admin {self.full_name} - {self.role}>"