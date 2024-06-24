"""Model for companies that provide services."""

from django.db import models

from apps.users.models import User


class Provider(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="provider")
    company_name = models.CharField(max_length=100)
    company_id_number = models.IntegerField()  # company identification number
    launch_year = models.IntegerField()
    address = models.CharField(max_length=255)
    ceo = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.user.email
