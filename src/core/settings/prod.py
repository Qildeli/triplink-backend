import json

import boto3

from core.settings.base import *  # noqa

DEBUG = False

ALLOWED_HOSTS = ["*"]


def get_secret(secret_name):
    try:
        client = boto3.client("secretsmanager", region_name="us-east-1")
        response = client.get_secret_value(SecretId=secret_name)
        secret_string = response["SecretString"]
        return json.loads(secret_string)
    except Exception as e:
        print(f"Error retrieving secret {secret_name}: {str(e)}")
        raise


# Retrieve secrets from AWS Secrets Manager
s3_secret_name = "prod/triplink-api/s3access"
db_secret_name = "dev/triplink-api/mypostgres"

s3_secrets = get_secret(s3_secret_name)
db_secrets = get_secret(db_secret_name)

# Database settings
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "HOST": db_secrets["host"],
        "PORT": db_secrets["port"],
        "NAME": db_secrets["dbname"],
        "USER": db_secrets["username"],
        "PASSWORD": db_secrets["password"],
    }
}

# AWS S3 settings
AWS_ACCESS_KEY_ID = s3_secrets["access_key_id"]
AWS_SECRET_ACCESS_KEY = s3_secrets["secret_access_key"]
AWS_STORAGE_BUCKET_NAME = s3_secrets["bucket_name"]
AWS_S3_REGION_NAME = s3_secrets["region"]
