from datetime import datetime, timedelta

from app.auth.repositories.auth_repository import AuthRepository
from app.auth.services.session_service import SessionService
from app.core.security.password import verify_password

from app.models.authentication.login_history import LoginHistory


class AuthService:

    MAX_ATTEMPTS = 5

    LOCK_TIME = 15

    def __init__(self):

        self.repository = AuthRepository()

    def authenticate(
            self,
            email,
            password,
            remember=False,
            ip_address=None,
            browser=None,
            operating_system=None
    ):

        user = self.repository.get_user_by_email(email)

        if not user:
            return None, "Invalid email or password."

        if user.locked_until:

            if user.locked_until > datetime.utcnow():

                return (
                    None,
                    "Your account is temporarily locked."
                )

        if not verify_password(
                user.password,
                password
        ):

            user.failed_attempts += 1

            if user.failed_attempts >= self.MAX_ATTEMPTS:

                user.locked_until = (
                        datetime.utcnow()
                        + timedelta(minutes=self.LOCK_TIME)
                )

            self.repository.update(user)

            return None, "Invalid email or password."

        if not user.email_verified:
            return (
                None,
                "Please verify your email before signing in."
            )

        user.failed_attempts = 0

        user.locked_until = None

        user.last_login = datetime.utcnow()

        self.repository.update(user)

        LoginHistory.create(
            user=user,
            ip_address=ip_address,
            browser=browser,
            operating_system=operating_system
        )

        SessionService.login(
            user,
            remember
        )

        return user, None