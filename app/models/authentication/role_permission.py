from app.extensions import db
from app.models.base import BaseModel


class RolePermission(BaseModel):

    __tablename__ = "role_permissions"

    role_id = db.Column(
        db.String(36),
        db.ForeignKey("roles.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    permission_id = db.Column(
        db.String(36),
        db.ForeignKey("permissions.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    allowed = db.Column(
        db.Boolean,
        default=True
    )

    role = db.relationship(
        "Role",
        backref=db.backref(
            "permissions",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    permission = db.relationship(
        "Permission",
        backref=db.backref(
            "roles",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    __table_args__ = (
        db.UniqueConstraint(
            "role_id",
            "permission_id",
            name="uq_role_permission"
        ),
    )