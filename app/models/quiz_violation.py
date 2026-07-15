# app/models/quiz_violation.py

from app.extensions import db
from .base import BaseModel


class QuizViolation(BaseModel):

    __tablename__ = "quiz_violations"

    attempt_id = db.Column(
        db.String(36),
        db.ForeignKey("quiz_attempts.id")
    )

    violation_type = db.Column(
        db.String(100)
    )

    description = db.Column(db.Text)

    timestamp = db.Column(db.DateTime)

    ip_address = db.Column(db.String(60))

    user_agent = db.Column(db.Text)