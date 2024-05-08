from rest_framework import serializers

from apps.destinations.models import Destination


class DestinationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Destination
        fields = (
            "name",
            "duration",
            "start_date",
            "end_date",
            "hotel_name",
            "hotel_stars",
        )
