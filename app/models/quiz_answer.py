from app.extensions import db
from .base import BaseModel


class QuizAnswer(BaseModel):

    __tablename__ = "quiz_answers"

    attempt_id = db.Column(
        db.String(36),
        db.ForeignKey("quiz_attempts.id")
    )

    question_id = db.Column(
        db.String(36),
        db.ForeignKey("question_bank.id")
    )

    selected_option = db.Column(db.String(10))

    typed_answer = db.Column(db.Text)

    canvas_json = db.Column(db.Text)

    latex_answer = db.Column(db.Text)

    score = db.Column(db.Float)

    auto_marked = db.Column(
        db.Boolean,
        default=False
    )