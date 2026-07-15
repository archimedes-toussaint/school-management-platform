from app.extensions import db
from .base import BaseModel


class QuizFeedback(BaseModel):

    __tablename__ = "quiz_feedback"

    attempt_id = db.Column(
        db.String(36),
        db.ForeignKey("quiz_attempts.id")
    )

    teacher_id = db.Column(
        db.String(36),
        db.ForeignKey("teachers.id")
    )

    comments = db.Column(db.Text)

    published = db.Column(
        db.Boolean,
        default=False
    )