from django.db import models

from apps.base.models import BaseModel
from apps.tours.models import Tour
from apps.users.models import User


class Booking(BaseModel):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="bookings"
    )  # user who booked a tour
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name="bookings")
    booked_at = models.DateTimeField(auto_now_add=True)
    booked = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user} booked {self.tour}"
