from flask import current_app
from flask import render_template

from app.mail.services.mail_service import MailService


class PasswordEmailService:

    @staticmethod
    def send_reset_link(
            user,
            token
    ):

        reset_link = (
            current_app.config["APP_URL"]
            + f"/auth/reset-password/{token}"
        )

        html = render_template(

            "mail/reset_password.html",

            user=user,

            reset_link=reset_link

        )

        MailService.send(

            subject="Reset Your Password",

            recipients=[user.email],

            html=html

        )