from app.extensions import db
from .base import BaseModel


class Quiz(BaseModel):

    __tablename__ = "quizzes"

    teacher_subject_id = db.Column(
        db.String(36),
        db.ForeignKey("teacher_subject.id")
    )

    title = db.Column(db.String(255))

    instructions = db.Column(db.Text)

    duration_minutes = db.Column(
        db.Integer,
        default=30
    )

    total_marks = db.Column(
        db.Float,
        default=100
    )

    randomize_questions = db.Column(
        db.Boolean,
        default=True
    )

    randomize_options = db.Column(
        db.Boolean,
        default=True
    )

    allow_review = db.Column(
        db.Boolean,
        default=False
    )

    published = db.Column(
        db.Boolean,
        default=False
    )

    start_time = db.Column(db.DateTime)

    end_time = db.Column(db.DateTime)