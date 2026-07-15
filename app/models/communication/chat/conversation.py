from app.extensions import db
from app.models.base import BaseModel


class Conversation(BaseModel):

    __tablename__ = "conversations"

    title = db.Column(db.String(255))

    conversation_type = db.Column(
        db.String(30),
        default="private"
    )

    created_by = db.Column(
        db.String(36),
        db.ForeignKey("users.id")
    )