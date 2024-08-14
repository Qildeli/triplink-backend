from rest_framework import serializers
from rest_framework.relations import PrimaryKeyRelatedField

from apps.hotels.models import Hotel
from apps.hotels.serializers import HotelSerializer
from apps.tours.models import Tour, TourImage


class TourImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = TourImage
        fields = ("id", "tour", "image", "thumbnail")
        extra_kwargs = {"tour": {"write_only": True}}


class TourSerializer(serializers.ModelSerializer):
    image = TourImageSerializer(many=True, read_only=True, source="images")
    user = PrimaryKeyRelatedField(read_only=True)
    hotel = HotelSerializer(many=True)

    class Meta:
        model = Tour
        fields = (
            "id",
            "tour_name",
            "description",
            "location",
            "start_date",
            "end_date",
            "duration",
            "initial_price",
            "available",
            "approved",
            "recommended",
            "image",
            "user",
            "hotel",
            "transfer_type",
            "insurance",
        )

        read_only_fields = (
            "id",
            "duration",
            "initial_price",
            "user",
        )

    def get_duration(self, obj):
        return obj.duration

    def get_initial_price(self, obj):
        return obj.initial_price

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["user"] = instance.user.id if instance.user else None
        return data

    def create(self, validated_data):
        hotels_data = validated_data.pop("hotel")
        user = self.context["request"].user
        tour = Tour.objects.create(user=user, **validated_data)

        for hotel_data in hotels_data:
            hotel = Hotel.objects.create(**hotel_data)
            tour.hotel.add(hotel)

        return tour
