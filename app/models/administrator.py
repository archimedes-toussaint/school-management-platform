from app.extensions import db
from .base import BaseModel


class Administrator(BaseModel):

    __tablename__ = "administrators"

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    designation = db.Column(
        db.String(120)
    )

    user = db.relationship("User")