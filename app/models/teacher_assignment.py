from app.extensions import db

from .base import BaseModel


class TeacherSubject(BaseModel):

    __tablename__ = "teacher_subject"

    teacher_id = db.Column(
        db.String(36),
        db.ForeignKey("teachers.id")
    )

    subject_id = db.Column(
        db.String(36),
        db.ForeignKey("subjects.id")
    )

    classroom_id = db.Column(
        db.String(36),
        db.ForeignKey("classrooms.id")
    )

    academic_year_id = db.Column(
        db.String(36),
        db.ForeignKey("academic_years.id")
    )