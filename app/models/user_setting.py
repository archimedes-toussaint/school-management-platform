from app.extensions import db
from .base import BaseModel


class UserSetting(BaseModel):

    __tablename__ = "user_settings"

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id")
    )

    dark_mode = db.Column(
        db.Boolean,
        default=False
    )

    language = db.Column(
        db.String(20),
        default="English"
    )

    notification_email = db.Column(
        db.Boolean,
        default=True
    )

    notification_sms = db.Column(
        db.Boolean,
        default=False
    )

    notification_push = db.Column(
        db.Boolean,
        default=True
    )