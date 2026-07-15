from app.extensions import db
from .base import BaseModel


class Gradebook(BaseModel):

    __tablename__ = "gradebooks"

    student_id = db.Column(
        db.String(36),
        db.ForeignKey("students.id")
    )

    teacher_subject_id = db.Column(
        db.String(36),
        db.ForeignKey("teacher_subject.id")
    )

    assignment_score = db.Column(
        db.Float,
        default=0
    )

    quiz_score = db.Column(
        db.Float,
        default=0
    )

    class_test_score = db.Column(
        db.Float,
        default=0
    )

    exam_score = db.Column(
        db.Float,
        default=0
    )

    total_score = db.Column(
        db.Float,
        default=0
    )

    grade = db.Column(
        db.String(5)
    )

    remarks = db.Column(db.Text)