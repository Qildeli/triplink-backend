import os
import uuid

from django.db import models

from apps.base.models import BaseModel
from apps.packages.models import PricingPackage
from apps.providers.models import Provider
from apps.users.models import User


def image_file_path(instance, filename):
    """Generate file path for new tour image."""

    ext = os.path.splitext(filename)[1]
    filename = f"{uuid.uuid4()}{ext}"

    return os.path.join("blogs", filename)


class Tour(BaseModel):
    """Model for tours"""

    tour_name = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(max_length=1250, null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)
    duration = models.DurationField(null=True, blank=True)
    available = models.BooleanField(default=True)
    approved = models.BooleanField(default=False)
    provider = models.ForeignKey(
        Provider, on_delete=models.CASCADE, related_name="tour", null=True, blank=True
    )
    pricing_package = models.ManyToManyField(PricingPackage, related_name="tour")
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="tours", null=True, blank=True
    )  # provider who owns/registers tour

    def __str__(self):
        return self.tour_name


class TourImage(BaseModel):
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to=image_file_path)
