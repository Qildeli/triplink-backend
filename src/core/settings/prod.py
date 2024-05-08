import os

from core.settings.base import *  # noqa

DEBUG = False

ALLOWED_HOSTS = ["*"]

STORAGES_OPTIONS = {
    "access_key": os.environ.get("AWS_ACCESS_KEY_ID"),
    "secret_key": os.environ.get("AWS_SECRET_ACCESS_KEY"),
    "bucket_name": os.environ.get("AWS_STORAGE_BUCKET_NAME"),
    "region_name": os.environ.get("AWS_S3_REGION_NAME"),
}

STORAGES = {
    "default": {
        "BACKEND": "storages.backends.s3.S3Storage",
        "OPTIONS": STORAGES_OPTIONS,
    },
    "staticfiles": {
        "BACKEND": "storages.backends.s3.S3Storage",
        "OPTIONS": STORAGES_OPTIONS,
    },
}
