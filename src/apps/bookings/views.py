from rest_framework import status
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from apps.bookings.serializers import BookingSerializer
from apps.utils.services.email import send_booking_notifications


class BookingCreateView(CreateAPIView):
    """Endpoint to create a new booking for a tour."""

    serializer_class = BookingSerializer
    permission_classes = (AllowAny,)

    def perform_create(self, serializer):
        booking = serializer.save(user=self.request.user)
        booking.booked = True
        booking.save()
        send_booking_notifications(booking)
        response_data = {
            "id": booking.id,
            "user": booking.user.id,
            "tour": booking.tour.id,
            "booked_at": booking.booked_at,
            "booked": booking.booked,
            "message": "Your booking has been received. Someone will contact you soon.",
        }
        return Response(response_data, status=status.HTTP_201_CREATED)
