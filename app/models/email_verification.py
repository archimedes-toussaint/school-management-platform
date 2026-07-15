from app.extensions import db
from .base import BaseModel


class EmailVerification(BaseModel):

    __tablename__ = "email_verifications"

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id")
    )

    token = db.Column(
        db.String(255),
        unique=True
    )

    expires_at = db.Column(db.DateTime)

    verified = db.Column(
        db.Boolean,
        default=False
    )