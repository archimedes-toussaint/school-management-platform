from app.extensions import db

from .base import BaseModel


class SubmissionFile(BaseModel):

    __tablename__ = "submission_files"

    submission_id = db.Column(
        db.String(36),
        db.ForeignKey("assignment_submissions.id")
    )

    file_name = db.Column(db.String(255))

    file_path = db.Column(db.String(255))

    mime_type = db.Column(db.String(100))

    file_size = db.Column(db.BigInteger)