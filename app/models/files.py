from app.extensions import db
from .base import BaseModel


class File(BaseModel):

    __tablename__ = "files"

    uploaded_by = db.Column(
        db.String(36),
        db.ForeignKey("users.id")
    )

    original_name = db.Column(db.String(255))

    stored_name = db.Column(db.String(255))

    extension = db.Column(db.String(20))

    mime_type = db.Column(db.String(100))

    size = db.Column(db.BigInteger)

    storage = db.Column(
        db.String(30),
        default="local"
    )

    path = db.Column(db.String(255))