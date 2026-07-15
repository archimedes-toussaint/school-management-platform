from app.extensions import db

from app.models.base import BaseModel


class Teacher(BaseModel):

    __tablename__ = "teachers"

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id"),
        unique=True
    )

    employee_number = db.Column(
        db.String(40),
        unique=True,
        nullable=False
    )

    qualification = db.Column(db.String(200))

    specialization = db.Column(db.String(255))

    employment_date = db.Column(db.Date)

    bio = db.Column(db.Text)

    user = db.relationship("User")