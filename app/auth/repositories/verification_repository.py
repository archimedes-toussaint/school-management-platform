from app.models.authentication.email_verification import (
    EmailVerification
)

from app.extensions import db


class VerificationRepository:

    @staticmethod
    def save(record):

        db.session.add(record)

        db.session.commit()

    @staticmethod
    def get(token):

        return EmailVerification.query.filter_by(
            token=token,
            verified=False
        ).first()