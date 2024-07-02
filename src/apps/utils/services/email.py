import json
import os

import boto3
from django.conf import settings
from django.template.loader import render_to_string

from apps.utils.token import TokenVerification

client = boto3.client(
    "lambda",
    region_name=os.environ.get("AWS_REGION"),
    aws_access_key_id=os.environ.get("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.environ.get("AWS_SECRET_ACCESS_KEY"),
)


def send_email(subject, message, to, sender="no-reply@triplink.ge", url=None, **kwargs):
    """Send email method using AWS Lambda function"""

    context = {
        'subject': subject,
        'message': message,
        'url': url
    }

    html_message = render_to_string('email_template.html', context)

    payload = {
        "sender": sender,
        "recipient": to,
        "subject": str(subject),
        "body": str(html_message),
    }

    # Invoke the Lambda function
    try:

        response = client.invoke(
            FunctionName=os.environ.get("LAMBDA_FUNCTION_NAME"),
            InvocationType="RequestResponse",
            Payload=json.dumps(payload),
        )
        response_payload = json.loads(response["Payload"].read())

        if response_payload.get("statusCode") == 200:
            return "Email sent successfully"
        else:
            raise Exception(response_payload.get("body"))

    except Exception as e:
        raise Exception("Failed to send email") from e


def send_password_reset_email(user):
    token = TokenVerification.generate_token(user_id=str(user.id), typ="password_reset")
    password_forget_url = f"{settings.FRONTEND_URL}/password-forget?token={token}"
    subject = "Password Reset Request"
    message = "Hi, click on the link to reset your password"
    send_email(subject, message, [user.email], url=password_forget_url)


def send_verification_email(user):
    token = TokenVerification.generate_token(
        user_id=str(user.id), typ="email_verification", time=60
    )
    verification_url = f"{settings.FRONTEND_URL}/verify-email?token={token}"
    subject = "Activate your account"
    message = "Please click the link below to verify your email address"
    send_email(subject, message, [user.email], url=verification_url)


def send_booking_notifications(booking):
    provider_email = booking.tour.user.email
    customer_email = booking.user.email

    subject_to_company = "New Tour Booking"
    message_to_company = "Your tour has been booked by someone."

    subject_to_user = "Booking Confirmation"
    message_to_user = "Your booking has been received. Someone will contact you soon."

    send_email(subject_to_company, message_to_company, [provider_email])
    send_email(subject_to_user, message_to_user, [customer_email])
