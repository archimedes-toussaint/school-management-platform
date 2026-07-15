from app.extensions import db
from app.models.base import BaseModel


class MenuItem(BaseModel):

    __tablename__ = "menu_items"

    menu_id = db.Column(
        db.String(36),
        db.ForeignKey("menus.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    group_id = db.Column(
        db.String(36),
        db.ForeignKey("menu_groups.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )

    parent_id = db.Column(
        db.String(36),
        db.ForeignKey("menu_items.id", ondelete="CASCADE"),
        nullable=True,
        index=True
    )

    title = db.Column(
        db.String(100),
        nullable=False
    )

    endpoint = db.Column(
        db.String(255),
        nullable=False
    )

    url = db.Column(
        db.String(255)
    )

    icon = db.Column(
        db.String(100)
    )

    permission_id = db.Column(
    db.String(36),
    db.ForeignKey("permissions.id", ondelete="SET NULL"),
    nullable=True,
    index=True
)

    permission = db.relationship(
    "Permission"
)

    badge = db.Column(
        db.String(50)
    )

    badge_color = db.Column(
        db.String(30)
    )

    feature_flag = db.Column(
        db.String(100)
    )

    open_in_new_tab = db.Column(
        db.Boolean,
        default=False
    )

    visible = db.Column(
        db.Boolean,
        default=True
    )

    sort_order = db.Column(
        db.Integer,
        default=0
    )

    active = db.Column(
        db.Boolean,
        default=True
    )

    # ==========================
    # Relationships
    # ==========================

    menu = db.relationship(
        "Menu",
        backref=db.backref(
            "items",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    group = db.relationship(
        "MenuGroup",
        backref=db.backref(
            "items",
            lazy=True
        )
    )

    parent = db.relationship(
        "MenuItem",
        remote_side="MenuItem.id",
        backref=db.backref(
            "children",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    __table_args__ = (
        db.UniqueConstraint(
            "menu_id",
            "endpoint",
            name="uq_menu_endpoint"
        ),
    )