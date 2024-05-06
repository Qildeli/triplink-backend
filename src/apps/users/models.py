from enum import Enum

from django.contrib.auth.models import AbstractUser
from django.core.validators import EmailValidator, MinLengthValidator
from django.db import models

from apps.base.models import BaseModel
from apps.users.managers import UserManager


class Roles(Enum):
    customer = "customer"
    provider = "provider"


class User(BaseModel, AbstractUser):
    objects = UserManager()

    email = models.CharField(max_length=256, unique=True, help_text="Email Field", validators=[EmailValidator()])
    password = models.CharField(
        max_length=512,
        help_text="Password Field",
        validators=[
            MinLengthValidator(8),
        ],
    )
    role = models.CharField(
        choices=[(role.value, role.value) for role in Roles],
        max_length=255,
        help_text="User Role Field",
        null=True,
        blank=True,
    )

    @staticmethod
    def get_user_role():
        return Roles
