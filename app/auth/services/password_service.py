import secrets

from datetime import datetime, timedelta
import token

from app.extensions import db

from app.core.security.password import hash_password

from app.models.authentication.password_reset import PasswordReset

from app.models.authentication.users import User

from app.auth.repositories.password_repository import (
    PasswordRepository
)


class PasswordService:

    TOKEN_EXPIRY = 30

    def __init__(self):

        self.repository = PasswordRepository()

    def create_reset_token(self, user):

        token = secrets.token_urlsafe(64)

        reset = PasswordReset(

            user_id=user.id,

            token=token,

            expires_at=datetime.utcnow()
            + timedelta(minutes=self.TOKEN_EXPIRY)

        )

        self.repository.save(reset)
        from app.mail.services.password_email_service import (
        PasswordEmailService
)

        PasswordEmailService.send_reset_link(
            user=user,
            token=token
        )

        return token

    def verify_token(self, token):

        reset = self.repository.find_by_token(token)

        if not reset:

            return None

        if reset.expired:

            return None

        return reset

    def reset_password(
            self,
            token,
            password
    ):

        reset = self.verify_token(token)

        if not reset:

            return False

        user = User.query.get(reset.user_id)

        user.password = hash_password(password)

        reset.used = True

        reset.used_at = datetime.utcnow()

        db.session.commit()

        return True