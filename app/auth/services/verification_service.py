import secrets

from datetime import datetime, timedelta

from app.extensions import db

from app.models.authentication.email_verification import (
    EmailVerification
)

from app.auth.repositories.verification_repository import (
    VerificationRepository
)

from app.mail.services.verification_email_service import (
    VerificationEmailService
)


class VerificationService:

    TOKEN_EXPIRY = 24

    def __init__(self):

        self.repository = VerificationRepository()

    def create_verification(self, user):

        token = secrets.token_urlsafe(64)

        verification = EmailVerification(

            user_id=user.id,

            token=token,

            expires_at=datetime.utcnow() +
            timedelta(hours=self.TOKEN_EXPIRY)

        )

        self.repository.save(
            verification
        )

        VerificationEmailService.send(
            user,
            token
        )

        return verification

    def verify(self, token):

        verification = self.repository.get(
            token
        )

        if verification is None:

            return False

        if verification.expired:

            return False

        verification.verified = True

        verification.verified_at = datetime.utcnow()

        verification.user.email_verified = True

        verification.user.email_verified_at = datetime.utcnow()

        db.session.commit()

        return True