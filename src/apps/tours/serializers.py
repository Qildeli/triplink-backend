from rest_framework import serializers

from apps.packages.serializers import PricingPackageSerializer
from apps.providers.serializers import ProviderSerializer
from apps.tours.models import Tour


class TourSerializer(serializers.ModelSerializer):
    provider = ProviderSerializer()
    pricing_package = PricingPackageSerializer(many=True)

    class Meta:
        model = Tour
        fields = (
            "id",
            "tour_name",
            "description",
            "location",
            "duration",
            "available",
            "approved",
            "provider",
            "pricing_package",
        )

        read_only_fields = ("id",)
