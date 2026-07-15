from app.extensions import db
from app.models.base import BaseModel


class Role(BaseModel):

    __tablename__ = "roles"

    name = db.Column(
        db.String(100),
        nullable=False,
        unique=True
    )

    code = db.Column(
        db.String(100),
        nullable=False,
        unique=True,
        index=True
    )

    description = db.Column(db.Text)

    is_system = db.Column(
        db.Boolean,
        default=False
    )

    active = db.Column(
        db.Boolean,
        default=True
    )