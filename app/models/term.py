from app.extensions import db

from .base import BaseModel


class Term(BaseModel):

    __tablename__ = "terms"

    name = db.Column(
        db.String(30),
        nullable=False
    )

    academic_year_id = db.Column(
        db.String(36),
        db.ForeignKey("academic_years.id")
    )

    academic_year = db.relationship("AcademicYear")