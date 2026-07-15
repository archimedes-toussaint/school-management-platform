from app.extensions import db
from app.models.base import BaseModel


class Menu(BaseModel):

    __tablename__ = "menus"

    school_id = db.Column(
        db.String(36),
        db.ForeignKey("schools.id", ondelete="CASCADE"),
        nullable=True,
        index=True
    )

    name = db.Column(
        db.String(100),
        nullable=False,
        unique=True
    )

    description = db.Column(db.Text)

    icon = db.Column(db.String(100))

    color = db.Column(db.String(20))

    sort_order = db.Column(
        db.Integer,
        default=0
    )

    active = db.Column(
        db.Boolean,
        default=True
    )

    school = db.relationship(
        "School",
        backref=db.backref(
            "menus",
            lazy=True
        )
    )