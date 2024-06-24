from rest_framework import serializers

from apps.hotels.models import Hotel


class HotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = ("id", "name", "stars", "price", "meal_type", "website_url")
