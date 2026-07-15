from app.extensions import db
from .base import BaseModel


class GradingScheme(BaseModel):

    __tablename__ = "grading_schemes"

    school_id = db.Column(
        db.String(36),
        db.ForeignKey("schools.id")
    )

    grade = db.Column(
        db.String(5)
    )

    minimum = db.Column(db.Float)

    maximum = db.Column(db.Float)

    remark = db.Column(
        db.String(100)
    )

    color = db.Column(
        db.String(20)
    )