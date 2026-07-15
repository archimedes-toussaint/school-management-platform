from flask import current_app
from flask_mail import Message

from app.extensions import mail


class MailService:

    @staticmethod
    def send(
        subject,
        recipients,
        html,
        sender=None
    ):

        message = Message(

            subject=subject,

            recipients=recipients,

            sender=sender or current_app.config["MAIL_DEFAULT_SENDER"]

        )

        message.html = html

        mail.send(message)