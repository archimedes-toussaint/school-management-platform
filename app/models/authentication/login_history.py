from datetime import datetime

from app.extensions import db
from app.models.base import BaseModel


class LoginHistory(BaseModel):

    __tablename__ = "login_histories"

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    ip_address = db.Column(db.String(100))
    browser = db.Column(db.String(255))
    operating_system = db.Column(db.String(255))
    login_time = db.Column(db.DateTime, default=datetime.utcnow)
    logout_time = db.Column(db.DateTime)
    successful = db.Column(db.Boolean, default=True)

    user = db.relationship(
        "User",
        backref=db.backref("login_history", lazy=True)
    )

    @classmethod
    def create(cls, user, ip_address, browser, operating_system):
        login = cls(
            user_id=user.id,
            ip_address=ip_address,
            browser=browser,
            operating_system=operating_system,
        )
        db.session.add(login)
        db.session.commit()
        return login