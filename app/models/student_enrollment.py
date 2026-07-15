from app.extensions import db

from .base import BaseModel


class SubjectEnrollment(BaseModel):

    __tablename__ = "subject_enrollments"

    student_id = db.Column(
        db.String(36),
        db.ForeignKey("students.id"),
        nullable=False
    )

    subject_id = db.Column(
        db.String(36),
        db.ForeignKey("subjects.id"),
        nullable=False
    )

    teacher_subject_id = db.Column(
        db.String(36),
        db.ForeignKey("teacher_subject.id")
    )

    academic_year_id = db.Column(
        db.String(36),
        db.ForeignKey("academic_years.id")
    )