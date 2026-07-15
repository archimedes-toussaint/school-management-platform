from datetime import datetime

from app.extensions import db
from app.models.base import BaseModel


class ReadReceipt(BaseModel):

    __tablename__ = "read_receipts"

    message_id = db.Column(
        db.String(36),
        db.ForeignKey("messages.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    delivered_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    read_at = db.Column(
        db.DateTime
    )

    message = db.relationship(
        "Message",
        backref=db.backref(
            "read_receipts",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    user = db.relationship(
        "User"
    )
