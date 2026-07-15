from flask import flash, render_template

from app.auth import auth_bp

from app.auth.forms.forget_password_form import (
    ForgotPasswordForm
)

from app.auth.repositories.auth_repository import (
    AuthRepository
)

from app.auth.services.password_service import (
    PasswordService
)


@auth_bp.route(
    "/forgot-password",
    methods=["GET", "POST"]
)
def forgot_password():

    form = ForgotPasswordForm()

    if form.validate_on_submit():

        repository = AuthRepository()

        user = repository.get_user_by_email(
            form.email.data
        )

        if user:

            service = PasswordService()

            token = service.create_reset_token(
                user
            )

            # Email will be sent here

        flash(

            "If the email exists, a reset link has been sent.",

            "success"

        )

    return render_template(

        "auth/forgot_password.html",

        form=form

    )