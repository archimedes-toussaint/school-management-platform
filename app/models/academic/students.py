from app.extensions import db

from app.models.base import BaseModel


class Student(BaseModel):

    __tablename__ = "students"

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id"),
        nullable=False,
        unique=True
    )

    admission_number = db.Column(
        db.String(30),
        unique=True,
        nullable=False
    )

    classroom_id = db.Column(
        db.String(36),
        db.ForeignKey("classrooms.id")
    )

    status = db.Column(
        db.String(30),
        default="Active"
    )

    guardian_name = db.Column(db.String(200))

    guardian_phone = db.Column(db.String(30))

    guardian_email = db.Column(db.String(255))

    house = db.Column(db.String(100))

    blood_group = db.Column(db.String(10))

    medical_condition = db.Column(db.Text)

    user = db.relationship("User")

    classroom = db.relationship("Classroom")