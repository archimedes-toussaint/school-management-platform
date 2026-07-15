from app.extensions import db
from app.models.base import BaseModel


class ConversationMember(BaseModel):

    __tablename__ = "conversation_members"

    conversation_id = db.Column(
        db.String(36),
        db.ForeignKey("conversations.id"),
        nullable=False
    )

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id"),
        nullable=False
    )

    is_admin = db.Column(
        db.Boolean,
        default=False
    )