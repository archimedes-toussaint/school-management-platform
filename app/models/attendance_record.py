from app.extensions import db

from .base import BaseModel


class Attendance(BaseModel):

    __tablename__ = "attendance"

    student_id = db.Column(
        db.String(36),
        db.ForeignKey("students.id")
    )

    classroom_id = db.Column(
        db.String(36),
        db.ForeignKey("classrooms.id")
    )

    attendance_date = db.Column(db.Date)

    status = db.Column(
        db.String(20)
    )

    remarks = db.Column(db.Text)