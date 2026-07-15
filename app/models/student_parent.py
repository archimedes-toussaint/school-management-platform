from app.extensions import db

from .base import BaseModel


class StudentParent(BaseModel):

    __tablename__ = "student_parent"

    student_id = db.Column(
        db.String(36),
        db.ForeignKey("students.id")
    )

    parent_id = db.Column(
        db.String(36),
        db.ForeignKey("parents.id")
    )

    primary_contact = db.Column(
        db.Boolean,
        default=False
    )