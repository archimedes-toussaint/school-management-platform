from app.extensions import db
from app.models.base import BaseModel


class FilePermission(BaseModel):

    __tablename__ = "file_permissions"

    file_id = db.Column(
        db.String(36),
        db.ForeignKey("files.id", ondelete="CASCADE")
    )

    role_id = db.Column(
        db.String(36),
        db.ForeignKey("roles.id", ondelete="CASCADE")
    )

    can_view = db.Column(
        db.Boolean,
        default=True
    )

    can_download = db.Column(
        db.Boolean,
        default=True
    )

    can_delete = db.Column(
        db.Boolean,
        default=False
    )

    can_edit = db.Column(
        db.Boolean,
        default=False
    )