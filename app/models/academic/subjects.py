from app.extensions import db

from .base import BaseModel


class Subject(BaseModel):

    __tablename__ = "subjects"

    name = db.Column(
        db.String(120),
        nullable=False
    )

    code = db.Column(
        db.String(20),
        unique=True
    )

    description = db.Column(db.Text)

    active = db.Column(
        db.Boolean,
        default=True
    )