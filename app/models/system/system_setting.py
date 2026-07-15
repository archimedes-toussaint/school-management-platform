from app.extensions import db
from app.models.base import BaseModel


class SystemSetting(BaseModel):

    __tablename__ = "system_settings"

    school_id = db.Column(
        db.String(36),
        db.ForeignKey("schools.id", ondelete="CASCADE"),
        nullable=True,
        index=True
    )

    category = db.Column(
        db.String(100),
        nullable=False,
        index=True
    )

    setting_key = db.Column(
        db.String(150),
        nullable=False,
        index=True
    )

    setting_value = db.Column(
        db.Text,
        nullable=False
    )

    data_type = db.Column(
        db.String(30),
        default="string"
    )

    description = db.Column(
        db.Text
    )

    editable = db.Column(
        db.Boolean,
        default=True
    )

    is_public = db.Column(
        db.Boolean,
        default=False
    )

    school = db.relationship(
        "School",
        backref=db.backref(
            "settings",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    __table_args__ = (
        db.UniqueConstraint(
            "school_id",
            "setting_key",
            name="uq_school_setting"
        ),
    )