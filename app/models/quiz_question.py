from app.extensions import db
from .base import BaseModel


class QuizQuestion(BaseModel):

    __tablename__ = "quiz_questions"

    quiz_id = db.Column(
        db.String(36),
        db.ForeignKey("quizzes.id")
    )

    question_id = db.Column(
        db.String(36),
        db.ForeignKey("question_bank.id")
    )

    order = db.Column(db.Integer)