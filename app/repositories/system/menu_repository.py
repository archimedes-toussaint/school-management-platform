from app.extensions import db
from app.models.base import BaseModel


class RoleMenu(BaseModel):

    __tablename__ = "role_menus"

    role_id = db.Column(
        db.String(36),
        db.ForeignKey("roles.id", ondelete="CASCADE"),
        nullable=False
    )

    menu_item_id = db.Column(
        db.String(36),
        db.ForeignKey("menu_items.id", ondelete="CASCADE"),
        nullable=False
    )

    can_view = db.Column(
        db.Boolean,
        default=True
    )