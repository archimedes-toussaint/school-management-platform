from app.extensions import db
from .base import BaseModel


class QuestionBank(BaseModel):

    __tablename__ = "question_bank"

    subject_id = db.Column(
        db.String(36),
        db.ForeignKey("subjects.id"),
        nullable=False
    )

    teacher_id = db.Column(
        db.String(36),
        db.ForeignKey("teachers.id"),
        nullable=False
    )

    title = db.Column(db.String(255))

    question = db.Column(db.Text)

    question_type = db.Column(
        db.String(40)
    )

    difficulty = db.Column(
        db.String(20),
        default="Medium"
    )

    marks = db.Column(
        db.Float,
        default=1
    )

    latex = db.Column(db.Text)

    image = db.Column(db.String(255))

    audio = db.Column(db.String(255))

    video = db.Column(db.String(255))

    active = db.Column(
        db.Boolean,
        default=True
    )