from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from apps.bookings.models import Booking
from apps.bookings.serializers import BookingSerializer
from apps.permissions import IsAdminOrOwnerOrSafeForProvider
from apps.utils.services.email import send_booking_notifications


class BookingViewSet(ModelViewSet):
    """Standard endpoints for a tour bookings."""

    serializer_class = BookingSerializer
    permission_classes = (IsAdminOrOwnerOrSafeForProvider,)

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser:
            return Booking.objects.all()

        # Customers can see only their bookings
        if user.role == "customer":
            return Booking.objects.filter(user=user)

        # Providers can see only bookings for tours they own
        if user.role == "provider":
            return Booking.objects.filter(tour__provider=user)

        # Other users see nothing
        return Booking.objects.none()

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
