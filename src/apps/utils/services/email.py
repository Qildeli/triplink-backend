import json
import os

import boto3
from django.urls import reverse

from apps.utils.token import TokenVerification

client = boto3.client(
    "lambda",
    region_name=os.environ.get("AWS_REGION"),
    aws_access_key_id=os.environ.get("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.environ.get("AWS_SECRET_ACCESS_KEY"),
)


def send_email(subject, message, to, sender="no-reply@triplink.ge", **kwargs):
    """Send email method using AWS Lambda function"""

    payload = {
        "sender": sender,
        "recipient": to,
        "subject": str(subject),
        "body": str(message),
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


def send_password_reset_email(user, url):
    token = TokenVerification.generate_token(user_id=str(user.id), typ="password_reset")
    # password_forget_url = f"{url(reverse('password-forget'))}?token={token}"
    password_forget_url = f"http://localhost:4200/password-forget/?token={token}"

    subject = "Password Reset Request"
    message = f"Hi, click on the link to reset password:\n{password_forget_url}"
    send_email(subject, message, [user.email])


def send_verification_email(user, url):
    token = TokenVerification.generate_token(
        user_id=str(user.id), typ="email_verification", time=60
    )
    # verification_url = f"{url(reverse('verify-email'))}?token={token}"
    verification_url = f"http://localhost:4200/verify-email/?token={token}"

    subject = "Activate your account"
    message = (
        f"Please click the link below to verify your email address: \n{verification_url}"
    )
    send_email(subject, message, [user.email])
