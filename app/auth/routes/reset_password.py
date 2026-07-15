from flask import (
    flash,
    redirect,
    render_template,
    url_for
)

from app.auth import auth_bp

from app.auth.forms.reset_password_form import (
    ResetPasswordForm
)

from app.auth.services.password_service import (
    PasswordService
)


@auth_bp.route(
    "/reset-password/<token>",
    methods=["GET", "POST"]
)
def reset_password(token):

    form = ResetPasswordForm()

    service = PasswordService()

    if form.validate_on_submit():

        success = service.reset_password(

            token,

            form.password.data

        )

        if success:

            flash(

                "Password changed successfully.",

                "success"

            )

            return redirect(

                url_for("auth.login")

            )

        flash(

            "Invalid or expired token.",

            "danger"

        )

    return render_template(

        "auth/reset_password.html",

        form=form

    )