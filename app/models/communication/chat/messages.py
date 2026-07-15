from app.extensions import db
from app.models.base import BaseModel


class Message(BaseModel):

    __tablename__ = "messages"

    conversation_id = db.Column(
        db.String(36),
        db.ForeignKey("conversations.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    sender_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    message = db.Column(
        db.Text,
        nullable=False
    )

    message_type = db.Column(
        db.String(30),
        default="text"
    )
    # text
    # image
    # video
    # audio
    # file
    # system

    edited = db.Column(
        db.Boolean,
        default=False
    )

    deleted = db.Column(
        db.Boolean,
        default=False
    )

    sender = db.relationship(
        "User"
    )

    conversation = db.relationship(
        "Conversation",
        backref=db.backref(
            "messages",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )