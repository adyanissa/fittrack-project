from app import db
from app.models.trainer import Trainer
from app.exceptions.errors import NotFoundError, BadRequestError
from app.repositories.trainer_repository import TrainerRepository


class TrainerService:
    def __init__(self):
        self.plan_repo = TrainerRepository()



def trainer_to_dict(t: Trainer) -> dict:
    return {
        "id": t.id,
        "full_name": t.full_name,
        "email": t.email,
        "phone": t.phone,
        "id_number": t.id_number,
        "specialization": t.specialization,
        "certification": t.certification,
        "hourly_rate": t.hourly_rate,
        "is_active": t.is_active,
        "created_at": t.created_at.isoformat() if t.created_at else None,
        "updated_at": t.updated_at.isoformat() if t.updated_at else None,
    }


def create_trainer(data: dict) -> dict:
    full_name = (data.get("full_name") or "").strip()
    email = (data.get("email") or "").strip()
    phone = (data.get("phone") or "").strip()
    id_number = (data.get("id_number") or "").strip()
    password_hash = data.get("password_hash")
    specialization = (data.get("specialization") or "").strip()
    certification = data.get("certification")
    hourly_rate = data.get("hourly_rate")
    is_active = data.get("is_active", True)

    if not full_name:
        raise BadRequestError("full_name is required")
    if not email:
        raise BadRequestError("email is required")
    if not phone:
        raise BadRequestError("phone is required")
    if not id_number:
        raise BadRequestError("id_number is required")
    if not password_hash:
        raise BadRequestError("password_hash is required")
    if not specialization:
        raise BadRequestError("specialization is required")

    if hourly_rate is not None:
        try:
            hourly_rate = float(hourly_rate)
        except ValueError:
            raise BadRequestError("hourly_rate must be a number")
        if hourly_rate < 0:
            raise BadRequestError("hourly_rate cannot be negative")

    t = Trainer(
        full_name=full_name,
        email=email,
        phone=phone,
        id_number=id_number,
        password_hash=password_hash,
        specialization=specialization,
        certification=certification,
        hourly_rate=hourly_rate,
        is_active=bool(is_active),
    )

    db.session.add(t)
    db.session.commit()
    return trainer_to_dict(t)


def get_trainer(trainer_id: int) -> dict:
    t = Trainer.query.get(trainer_id)
    if not t:
        raise NotFoundError("Trainer not found")
    return trainer_to_dict(t)


def update_trainer(trainer_id: int, data: dict) -> dict:
    t = Trainer.query.get(trainer_id)
    if not t:
        raise NotFoundError("Trainer not found")

    if "full_name" in data and data["full_name"] is not None:
        name = str(data["full_name"]).strip()
        if not name:
            raise BadRequestError("full_name cannot be empty")
        t.full_name = name

    if "email" in data and data["email"] is not None:
        email = str(data["email"]).strip()
        if not email:
            raise BadRequestError("email cannot be empty")
        t.email = email

    if "phone" in data and data["phone"] is not None:
        phone = str(data["phone"]).strip()
        if not phone:
            raise BadRequestError("phone cannot be empty")
        t.phone = phone

    if "id_number" in data and data["id_number"] is not None:
        id_number = str(data["id_number"]).strip()
        if not id_number:
            raise BadRequestError("id_number cannot be empty")
        t.id_number = id_number

    if "password_hash" in data and data["password_hash"] is not None:
        t.password_hash = data["password_hash"]

    if "specialization" in data and data["specialization"] is not None:
        spec = str(data["specialization"]).strip()
        if not spec:
            raise BadRequestError("specialization cannot be empty")
        t.specialization = spec

    if "certification" in data:
        t.certification = data["certification"]

    if "hourly_rate" in data:
        hr = data["hourly_rate"]
        if hr is None:
            t.hourly_rate = None
        else:
            try:
                hr = float(hr)
            except ValueError:
                raise BadRequestError("hourly_rate must be a number")
            if hr < 0:
                raise BadRequestError("hourly_rate cannot be negative")
            t.hourly_rate = hr

    if "is_active" in data:
        t.is_active = bool(data["is_active"])

    db.session.commit()
    return trainer_to_dict(t)
