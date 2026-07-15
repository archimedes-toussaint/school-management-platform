from app.extensions import db

from .base import BaseModel


class Announcement(BaseModel):

    __tablename__ = "announcements"

    title = db.Column(
        db.String(255),
        nullable=False
    )

    message = db.Column(
        db.Text,
        nullable=False
    )

    sender_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id")
    )

    publish_date = db.Column(db.DateTime)

    expires_on = db.Column(db.DateTime)

    important = db.Column(
        db.Boolean,
        default=False
    )