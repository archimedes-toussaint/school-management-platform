# app/models/competency.py

from app.extensions import db
from .base import BaseModel


class Competency(BaseModel):

    __tablename__ = "competencies"

    name = db.Column(
        db.String(255),
        nullable=False
    )

    description = db.Column(db.Text)

    subject_id = db.Column(
        db.String(36),
        db.ForeignKey("subjects.id")
    )