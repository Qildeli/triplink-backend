from enum import Enum

from django.contrib.auth.models import AbstractUser
from django.core.validators import EmailValidator, MinLengthValidator
from django.db import models

from apps.base.models import BaseModel
from apps.shared.models import PhoneCode
from apps.users.managers import UserManager
from apps.utils.custom_validators import only_numbers_validator


class Roles(Enum):
    customer = "customer"
    provider = "provider"


class User(BaseModel, AbstractUser):
    objects = UserManager()

    username = None
    email = models.CharField(
        max_length=256,
        unique=True,
        help_text="Email Field",
        validators=[EmailValidator()],
    )
    password = models.CharField(
        max_length=512,
        help_text="Password Field",
        validators=[
            MinLengthValidator(8),
        ],
    )
    phone_code = models.ForeignKey(
        PhoneCode, on_delete=models.SET_NULL, null=True, blank=True
    )
    contact_number = models.CharField(
        max_length=255,
        validators=[only_numbers_validator],
        unique=True,
        null=True,
        blank=True,
    )
    role = models.CharField(
        choices=[(role.value, role.value) for role in Roles],
        max_length=255,
        help_text="User Role Field",
        null=True,
        blank=True,
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email

    @staticmethod
    def get_user_role():
        return Roles
