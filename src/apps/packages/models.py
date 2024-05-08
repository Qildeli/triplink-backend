from django.db import models

from apps.base.models import BaseModel
from apps.destinations.models import Destination


class PricingPackage(BaseModel):
    """Model for pricing packages within a tour"""

    price = models.DecimalField(max_digits=10, decimal_places=2)
    destinations = models.ManyToManyField(Destination, related_name="pricing_package")

    def __str__(self):
        return f"{self.price} - {self.destinations}"
