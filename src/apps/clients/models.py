"""End users model"""

from django.db import models

from apps.users.models import User


class Client(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='client')
