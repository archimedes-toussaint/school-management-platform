from app.extensions import db
from .base import BaseModel


class ReportCard(BaseModel):

    __tablename__ = "report_cards"

    student_id = db.Column(
        db.String(36),
        db.ForeignKey("students.id")
    )

    academic_year_id = db.Column(
        db.String(36),
        db.ForeignKey("academic_years.id")
    )

    term_id = db.Column(
        db.String(36),
        db.ForeignKey("terms.id")
    )

    average = db.Column(
        db.Float,
        default=0
    )

    overall_position = db.Column(
        db.Integer
    )

    class_size = db.Column(
        db.Integer
    )

    principal_comment = db.Column(db.Text)

    class_teacher_comment = db.Column(db.Text)

    pdf_path = db.Column(db.String(255))

    published = db.Column(
        db.Boolean,
        default=False
    )