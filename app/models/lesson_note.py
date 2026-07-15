from app.extensions import db

from .base import BaseModel


class LessonNote(BaseModel):

    __tablename__ = "lesson_notes"

    teacher_subject_id = db.Column(
        db.String(36),
        db.ForeignKey("teacher_subject.id")
    )

    title = db.Column(
        db.String(255),
        nullable=False
    )

    description = db.Column(db.Text)

    attachment = db.Column(db.String(255))

    visible = db.Column(
        db.Boolean,
        default=True
    )