from app.extensions import db
from app.models.base import BaseModel


class File(BaseModel):

    __tablename__ = "files"

    uploaded_by = db.Column(
        db.String(36),
        db.ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )

    original_name = db.Column(
        db.String(255),
        nullable=False
    )

    stored_name = db.Column(
        db.String(255),
        nullable=False,
        unique=True
    )

    extension = db.Column(
        db.String(20),
        nullable=False
    )

    mime_type = db.Column(
        db.String(100),
        nullable=False
    )

    size = db.Column(
        db.BigInteger,
        nullable=False
    )

    checksum = db.Column(
        db.String(128),
        unique=True
    )

    storage = db.Column(
        db.String(30),
        default="local"
    )

    disk = db.Column(
        db.String(30),
        default="public"
    )

    path = db.Column(
        db.String(500),
        nullable=False
    )

    thumbnail_path = db.Column(
        db.String(500)
    )

    is_public = db.Column(
        db.Boolean,
        default=False
    )

    downloads = db.Column(
        db.Integer,
        default=0
    )

    uploader = db.relationship("User")