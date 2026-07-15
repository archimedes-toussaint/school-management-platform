from app.extensions import db
from app.models.base import BaseModel


class Permission(BaseModel):

    __tablename__ = "permissions"

    name = db.Column(
        db.String(150),
        nullable=False,
        unique=True
    )

    code = db.Column(
        db.String(150),
        nullable=False,
        unique=True,
        index=True
    )

    description = db.Column(db.Text)

    module = db.Column(
        db.String(100)
    )

    active = db.Column(
        db.Boolean,
        default=True
    )