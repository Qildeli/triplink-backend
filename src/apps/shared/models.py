from django.db import models


class PhoneCode(models.Model):
    country = models.CharField(max_length=255)
    code = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.country} {self.code}"
