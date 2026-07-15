from app.extensions import db
from app.models.base import BaseModel


class MenuGroup(BaseModel):

    __tablename__ = "menu_groups"

    school_id = db.Column(
        db.String(36),
        db.ForeignKey("schools.id", ondelete="CASCADE"),
        nullable=True,
        index=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    icon = db.Column(
        db.String(100)
    )

    color = db.Column(
        db.String(20)
    )

    description = db.Column(
        db.Text
    )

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
            "menu_groups",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    __table_args__ = (
        db.UniqueConstraint(
            "school_id",
            "name",
            name="uq_school_menu_group"
        ),
    )