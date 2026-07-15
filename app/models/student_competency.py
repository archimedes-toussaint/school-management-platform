from app.extensions import db
from .base import BaseModel


class StudentCompetency(BaseModel):

    __tablename__ = "student_competencies"

    student_id = db.Column(
        db.String(36),
        db.ForeignKey("students.id")
    )

    competency_id = db.Column(
        db.String(36),
        db.ForeignKey("competencies.id")
    )

    rating = db.Column(
        db.String(20)
    )

    remarks = db.Column(db.Text)