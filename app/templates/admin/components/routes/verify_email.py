from flask import flash
from flask import redirect
from flask import url_for

from app.auth import auth_bp

from app.auth.services.verification_service import (
    VerificationService
)


@auth_bp.get(
    "/verify-email/<token>"
)
def verify_email(token):

    service = VerificationService()

    success = service.verify(
        token
    )

    if success:

        flash(

            "Email verified successfully.",

            "success"

        )

    else:

        flash(

            "Verification link is invalid or has expired.",

            "danger"

        )

    return redirect(
        url_for("auth.login")
    )