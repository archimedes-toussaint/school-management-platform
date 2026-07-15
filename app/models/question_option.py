from app.extensions import db
from .base import BaseModel


class QuestionOption(BaseModel):

    __tablename__ = "question_options"

    question_id = db.Column(
        db.String(36),
        db.ForeignKey("question_bank.id"),
        nullable=False
    )

    option_letter = db.Column(
        db.String(5)
    )

    option_text = db.Column(db.Text)

    image = db.Column(db.String(255))

    is_correct = db.Column(
        db.Boolean,
        default=False
    )