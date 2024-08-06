from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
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
        tour = serializer.validated_data["tour"]
        user = self.request.user
        if Booking.objects.filter(user=user, tour=tour).exists():
            raise ValidationError({"detail": "You have already booked this tour."})

        booking = serializer.save(user=user)
        booking.booked = True
        booking.save()

        send_booking_notifications(booking)

    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
