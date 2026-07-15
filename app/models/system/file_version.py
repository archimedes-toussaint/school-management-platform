from app.extensions import db
from app.models.base import BaseModel


class FileVersion(BaseModel):

    __tablename__ = "file_versions"

    file_id = db.Column(
        db.String(36),
        db.ForeignKey("files.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    version = db.Column(
        db.Integer,
        nullable=False
    )

    path = db.Column(
        db.String(500),
        nullable=False
    )

    uploaded_by = db.Column(
        db.String(36),
        db.ForeignKey("users.id")
    )

    file = db.relationship(
        "File",
        backref=db.backref(
            "versions",
            cascade="all, delete-orphan",
            lazy=True
        )
    )