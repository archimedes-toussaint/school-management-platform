from app.extensions import db

from .base import BaseModel


class AssignmentAttachment(BaseModel):

    __tablename__ = "assignment_attachments"

    assignment_id = db.Column(
        db.String(36),
        db.ForeignKey("assignments.id")
    )

    file_name = db.Column(db.String(255))

    file_path = db.Column(db.String(255))

    mime_type = db.Column(db.String(100))

    file_size = db.Column(db.BigInteger)