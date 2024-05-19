import logging

from django.conf import settings
from django.core.mail import send_mail


class SendEmail:
    email_from = settings.EMAIL_HOST_USER

    @classmethod
    def send_email(cls, subject, message, to, **kwargs):
        try:
            send_mail(subject, message, cls.email_from, to, **kwargs)
            return "Email sent successfully"
        except Exception as e:
            logging.error(f"There was an error sending an email. \n{e}")
            raise Exception("Failed to send email") from e
