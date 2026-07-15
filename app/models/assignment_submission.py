from app.extensions import db

from .base import BaseModel


class AssignmentSubmission(BaseModel):

    __tablename__ = "assignment_submissions"

    assignment_id = db.Column(
        db.String(36),
        db.ForeignKey("assignments.id")
    )

    student_id = db.Column(
        db.String(36),
        db.ForeignKey("students.id")
    )

    submission_type = db.Column(
        db.String(50)
    )

    canvas_json = db.Column(db.Text)

    typed_answer = db.Column(db.Text)

    score = db.Column(db.Float)

    graded = db.Column(
        db.Boolean,
        default=False
    )

    submitted_at = db.Column(db.DateTime)