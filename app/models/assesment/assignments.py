from app.extensions import db

from .base import BaseModel


class Assignment(BaseModel):

    __tablename__ = "assignments"

    teacher_subject_id = db.Column(
        db.String(36),
        db.ForeignKey("teacher_subject.id")
    )

    title = db.Column(
        db.String(255),
        nullable=False
    )

    instructions = db.Column(db.Text)

    due_date = db.Column(db.DateTime)

    total_marks = db.Column(
        db.Integer,
        default=100
    )

    submission_type = db.Column(
        db.String(50)
    )

    allow_resubmission = db.Column(
        db.Boolean,
        default=True
    )

    published = db.Column(
        db.Boolean,
        default=False
    )