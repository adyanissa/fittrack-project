# app/models/workout_item.py
from app import db


class WorkoutItem(db.Model):
    __tablename__ = "workout_items"

    id = db.Column(db.Integer, primary_key=True)

    plan_id = db.Column(db.Integer, db.ForeignKey("workout_plans.id"), nullable=False, index=True)

    _exercise_name = db.Column("exercise_name", db.String(120), nullable=False)
    _sets = db.Column("sets", db.Integer, nullable=False)
    _reps = db.Column("reps", db.Integer, nullable=False)

    _target_weight = db.Column("target_weight", db.Float, nullable=True)
    _notes = db.Column("notes", db.String(250), nullable=True)

    plan = db.relationship("WorkoutPlan", back_populates="items")

    @property
    def exercise_name(self):
        return self._exercise_name

    @exercise_name.setter
    def exercise_name(self, value):
        self._exercise_name = (value or "").strip()

    @property
    def sets(self):
        return self._sets

    @sets.setter
    def sets(self, value):
        value = int(value)
        if value <= 0:
            raise ValueError("Sets must be a positive integer")
        self._sets = value

    @property
    def reps(self):
        return self._reps

    @reps.setter
    def reps(self, value):
        value = int(value)
        if value <= 0:
            raise ValueError("Reps must be a positive integer")
        self._reps = value

    @property
    def target_weight(self):
        return self._target_weight

    @target_weight.setter
    def target_weight(self, value):
        if value is None:
            self._target_weight = None
            return
        value = float(value)
        if value < 0:
            raise ValueError("Target weight cannot be negative")
        self._target_weight = value

    @property
    def notes(self):
        return self._notes

    @notes.setter
    def notes(self, value):
        self._notes = None if value is None else str(value).strip()
