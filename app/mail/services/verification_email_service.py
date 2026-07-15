from flask import current_app
from flask import render_template

from app.mail.services.mail_service import MailService


class VerificationEmailService:

    @staticmethod
    def send(
            user,
            token
    ):

        verification_link = (

            current_app.config["APP_URL"]

            + f"/auth/verify-email/{token}"

        )

        html = render_template(

            "mail/verify_email.html",

            user=user,

            verification_link=verification_link

        )

        MailService.send(

            subject="Verify Your Email",

            recipients=[user.email],

            html=html

        )