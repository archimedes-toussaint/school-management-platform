from app.extensions import db
from .base import BaseModel


class Notification(BaseModel):

    __tablename__ = "notifications"

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id")
    )

    title = db.Column(db.String(255))

    message = db.Column(db.Text)

    notification_type = db.Column(
        db.String(50)
    )

    is_read = db.Column(
        db.Boolean,
        default=False
    )

    action_url = db.Column(db.String(255))