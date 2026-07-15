from app.extensions import db
from app.models.base import BaseModel


class UserRole(BaseModel):

    __tablename__ = "user_roles"

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    role_id = db.Column(
        db.String(36),
        db.ForeignKey("roles.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    active = db.Column(
        db.Boolean,
        default=True
    )

    user = db.relationship(
        "User",
        backref=db.backref(
            "user_roles",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    role = db.relationship(
        "Role",
        backref=db.backref(
            "users",
            lazy=True,
            cascade="all, delete-orphan"
        )
    )

    __table_args__ = (
        db.UniqueConstraint(
            "user_id",
            "role_id",
            name="uq_user_role"
        ),
    )