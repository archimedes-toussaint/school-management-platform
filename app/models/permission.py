from app.extensions import db
from .base import BaseModel

class Permission(BaseModel):

    __tablename__ = "permissions"

    name = db.Column(
        db.String(150),
        unique=True,
        nullable=False
    )

    description = db.Column(db.Text)