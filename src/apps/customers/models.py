"""End users model"""

from django.db import models

from apps.users.models import User


class Customer(models.Model):
    objects = None
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="customer")

    def __str__(self):
        return self.user.email
