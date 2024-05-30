import json
import os

import boto3


class Email:
    # AWS Lambda client
    client = boto3.client(
        "lambda",
        region_name=os.environ.get("AWS_REGION"),
        aws_access_key_id=os.environ.get("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.environ.get("AWS_SECRET_ACCESS_KEY"),
    )

    @classmethod
    def send(cls, subject, message, to, sender="no-reply@triplink.ge", **kwargs):
        """Send email method using AWS Lambda function"""

        payload = {"sender": sender, "recipient": to, "subject": subject, "body": message}

        # Invoke the Lambda function
        try:
            response = cls.client.invoke(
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


def send_password_reset_email(user, token):
    subject = "Password Reset Request",
    message = f"Hi, click on the link to reset password:\n{password_forget_url}",
    Email.send(user.email, token)
