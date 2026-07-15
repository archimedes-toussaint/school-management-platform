from datetime import datetime

from app.extensions import db
from app.models.base import BaseModel


class PasswordReset(BaseModel):

    __tablename__ = "password_resets"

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

    used = db.Column(
        db.Boolean,
        default=False
    )

    used_at = db.Column(
        db.DateTime
    )

    created_ip = db.Column(
        db.String(100)
    )

    user = db.relationship(
        "User",
        backref=db.backref(
            "password_resets",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    @property
    def expired(self):

        return datetime.utcnow() > self.expires_at