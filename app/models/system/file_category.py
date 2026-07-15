from app.extensions import db
from app.models.base import BaseModel


class FileCategory(BaseModel):

    __tablename__ = "file_categories"

    name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    icon = db.Column(db.String(100))

    color = db.Column(db.String(20))