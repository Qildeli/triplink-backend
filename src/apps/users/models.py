from django.contrib.auth.models import AbstractUser
from django.db import models

from apps.base.models import BaseModel
from apps.users.managers import UserManager


class User(BaseModel, AbstractUser):
    objects = UserManager()

    is_client = models.BooleanField(default=False)
    is_provider = models.BooleanField(default=False)
