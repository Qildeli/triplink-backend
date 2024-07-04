from enum import Enum

from django.db import models

from apps.base.models import BaseModel
from apps.users.models import User


class Status(Enum):
    PENDING = 'Pending'
    COMPLETED = 'Completed'
    FAILED = 'Failed'


class Currency(Enum):
    USD = 'USD'
    EUR = 'EUR'
    GEL = 'GEL'


class Payment(BaseModel):
    """Model for Payment object"""

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    currency = models.CharField(max_length=3, choices=[(tag.name, tag.value) for tag in Currency], default=Currency.GEL)
    status = models.CharField(max_length=10, choices=[(tag.name, tag.value) for tag in Status], default=Status.PENDING)
    
    def __str__(self):
        return f"Payment {self.id} - {self.status}"
