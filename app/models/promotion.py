from app.extensions import db

from .base import BaseModel


class Promotion(BaseModel):

    __tablename__ = "promotions"

    student_id = db.Column(
        db.String(36),
        db.ForeignKey("students.id")
    )

    from_class = db.Column(
        db.String(36),
        db.ForeignKey("classrooms.id")
    )

    to_class = db.Column(
        db.String(36),
        db.ForeignKey("classrooms.id")
    )

    promoted_on = db.Column(db.Date)

    remarks = db.Column(db.Text)
