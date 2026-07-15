from app.extensions import db
from app.models.base import BaseModel


class MessageAttachment(BaseModel):

    __tablename__ = "message_attachments"

    message_id = db.Column(
        db.String(36),
        db.ForeignKey("messages.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    file_id = db.Column(
        db.String(36),
        db.ForeignKey("files.id", ondelete="CASCADE"),
        nullable=False
    )

    uploaded_by = db.Column(
        db.String(36),
        db.ForeignKey("users.id"),
        nullable=False
    )

    message = db.relationship(
        "Message",
        backref=db.backref(
            "attachments",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    file = db.relationship(
        "File",
        lazy="joined"
    )

    uploader = db.relationship(
        "User"
    )