from app.extensions import db
from .base import BaseModel


class QuizAttempt(BaseModel):

    __tablename__ = "quiz_attempts"

    quiz_id = db.Column(
        db.String(36),
        db.ForeignKey("quizzes.id")
    )

    student_id = db.Column(
        db.String(36),
        db.ForeignKey("students.id")
    )

    started_at = db.Column(db.DateTime)

    submitted_at = db.Column(db.DateTime)

    score = db.Column(db.Float)

    percentage = db.Column(db.Float)

    status = db.Column(
        db.String(30),
        default="In Progress"
    )

    attempt_number = db.Column(
        db.Integer,
        default=1
    )