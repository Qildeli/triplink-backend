from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from apps.bookings.models import Booking
from apps.bookings.serializers import BookingSerializer
from apps.utils.services.email import send_booking_notifications


class BookingViewSet(ModelViewSet):
    """Endpoint to create a new booking for a tour."""

    serializer_class = BookingSerializer
    permission_classes = (IsAuthenticated,)
    queryset = Booking.objects.all()

    def perform_create(self, serializer):
        booking = serializer.save(user=self.request.user)
        booking.booked = True
        booking.save()
        send_booking_notifications(booking)

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        if response.status_code == status.HTTP_201_CREATED:
            response.data.update(
                {
                    "message": "Your booking has been received. Someone will contact you soon."
                }
            )
        return response
