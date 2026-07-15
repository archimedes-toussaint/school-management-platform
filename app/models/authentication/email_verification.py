from datetime import datetime

from app.extensions import db
from app.models.base import BaseModel


class EmailVerification(BaseModel):

    __tablename__ = "email_verifications"

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    token = db.Column(
        db.String(255),
        unique=True,
        nullable=False,
        index=True
    )

    expires_at = db.Column(
        db.DateTime,
        nullable=False
    )

    verified = db.Column(
        db.Boolean,
        default=False
    )

    verified_at = db.Column(
        db.DateTime
    )

    user = db.relationship(
        "User",
        backref=db.backref(
            "email_verifications",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    @property
    def expired(self):
        return datetime.utcnow() > self.expires_at