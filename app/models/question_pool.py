from app.extensions import db
from .base import BaseModel


class QuestionPool(BaseModel):

    __tablename__ = "question_pools"

    name = db.Column(
        db.String(200),
        nullable=False
    )

    description = db.Column(db.Text)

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

    total_questions = db.Column(
        db.Integer,
        default=0
    )