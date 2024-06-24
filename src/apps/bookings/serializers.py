from rest_framework import serializers

from apps.bookings.models import Booking


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ("id", "user", "tour", "booked_at", "booked")
        read_only_fields = ("id", "user", "booked_at", "booked")

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["user"] = instance.user.id if instance.user else None
        return data
