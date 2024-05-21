from django.db import models

from apps.base.models import BaseModel
from apps.packages.models import PricingPackage
from apps.providers.models import Provider
from apps.users.models import User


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
    )

    def __str__(self):
        return self.tour_name
