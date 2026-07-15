from app.extensions import db
from .base import BaseModel


class QuizSession(BaseModel):

    __tablename__ = "quiz_sessions"

    attempt_id = db.Column(
        db.String(36),
        db.ForeignKey("quiz_attempts.id")
    )

    session_token = db.Column(
        db.String(255),
        unique=True
    )

    browser = db.Column(db.String(255))

    operating_system = db.Column(db.String(255))

    device_type = db.Column(db.String(50))

    ip_address = db.Column(db.String(60))

    started_at = db.Column(db.DateTime)

    ended_at = db.Column(db.DateTime)

    active = db.Column(
        db.Boolean,
        default=True
    )