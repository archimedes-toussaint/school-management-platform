from app.extensions import db

from .base import BaseModel


class Parent(BaseModel):

    __tablename__ = "parents"

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id"),
        unique=True
    )

    occupation = db.Column(db.String(200))

    address = db.Column(db.Text)

    relationship = db.Column(db.String(50))

    user = db.relationship("User")