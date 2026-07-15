from app.extensions import db

from .base import BaseModel


class AcademicYear(BaseModel):

    __tablename__ = "academic_years"

    name = db.Column(
        db.String(50),
        nullable=False
    )

    start_date = db.Column(db.Date)

    end_date = db.Column(db.Date)

    active = db.Column(
        db.Boolean,
        default=False
    )