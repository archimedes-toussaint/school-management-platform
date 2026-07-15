from app.extensions import db
from .base import BaseModel


class QuestionPoolItem(BaseModel):

    __tablename__ = "question_pool_items"

    pool_id = db.Column(
        db.String(36),
        db.ForeignKey("question_pools.id")
    )

    question_id = db.Column(
        db.String(36),
        db.ForeignKey("question_bank.id")
    )