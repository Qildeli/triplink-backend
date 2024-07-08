import boto3
from django.conf import settings


def send_verification_code(phone_number, verification_code):
    """Send verification code to verify phone number."""

    sns_client = boto3.client(
        "sns",
        aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
        aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
        region_name=settings.AWS_REGION_NAME,
    )

    message = f"Your verification code is: {verification_code}"
    response = sns_client.publish(PhoneNumber=phone_number, Message=message)
    return response
