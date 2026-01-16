# app/models/trainer.py
from app import db
from app.models.person import Person


class Trainer(Person):
    __tablename__ = "trainers"

    id = db.Column(db.Integer, db.ForeignKey("persons.id"), primary_key=True)

    _specialization = db.Column("specialization", db.String(100), nullable=False)
    _certification = db.Column("certification", db.String(200), nullable=True)
    _hourly_rate = db.Column("hourly_rate", db.Float, nullable=True)
    _is_active = db.Column("is_active", db.Boolean, default=True, nullable=False)

    __mapper_args__ = {"polymorphic_identity": "trainer"}

    @property
    def specialization(self):
        return self._specialization

    @specialization.setter
    def specialization(self, value):
        self._specialization = (value or "").strip()

    @property
    def certification(self):
        return self._certification

    @certification.setter
    def certification(self, value):
        self._certification = None if value is None else str(value).strip()

    @property
    def hourly_rate(self):
        return self._hourly_rate

    @hourly_rate.setter
    def hourly_rate(self, value):
        if value is None:
            self._hourly_rate = None
            return
        value = float(value)
        if value < 0:
            raise ValueError("Hourly rate cannot be negative")
        self._hourly_rate = value

    @property
    def is_active(self):
        return self._is_active

    @is_active.setter
    def is_active(self, value):
        self._is_active = bool(value)
