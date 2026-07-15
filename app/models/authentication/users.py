from flask_login import UserMixin

from app.extensions import db

from app.models.base import BaseModel


class User(UserMixin, BaseModel):

    __tablename__ = "users"

    first_name = db.Column(db.String(100), nullable=False)
    middle_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100), nullable=False)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    phone = db.Column(db.String(20))
    password_hash = db.Column(db.String(255), nullable=False)
    profile_picture = db.Column(db.String(255))
    gender = db.Column(db.String(20))
    date_of_birth = db.Column(db.Date)
    last_login = db.Column(db.DateTime)
    login_attempts = db.Column(db.Integer, default=0)
    failed_attempts = db.Column(db.Integer, default=0)
    locked_until = db.Column(db.DateTime)
    last_activity = db.Column(db.DateTime)
    email_verified = db.Column(db.Boolean, default=False)
    email_verified_at = db.Column(db.DateTime)
    account_locked = db.Column(db.Boolean, default=False)
    school_id = db.Column(db.String(36), db.ForeignKey("schools.id"), nullable=False)
    school = db.relationship("School")

    def get_id(self):
        return self.id

    def roles(self):
        return [ur.role for ur in self.user_roles if ur.active]

    def permissions(self):
        permissions = []
        for user_role in self.user_roles:
            role = user_role.role
            for role_permission in role.permissions:
                if role_permission.allowed:
                    permissions.append(role_permission.permission.code)
        return list(set(permissions))

    def has_permission(self, permission):
        return permission in self.permissions()
