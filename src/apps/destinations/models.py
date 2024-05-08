from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

from apps.base.models import BaseModel


class Destination(BaseModel):
    """Model for destinations within a tour package"""
    name = models.CharField(max_length=255)
    duration = models.DurationField(null=True, blank=True)
    start_date = models.DateTimeField(null=True, blank=True)
    end_date = models.DateTimeField(null=True, blank=True)
    hotel_name = models.CharField(max_length=255, null=True, blank=True)
    hotel_stars = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], default=None)

    def __str__(self):
        return self.name
