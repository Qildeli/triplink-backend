from rest_framework import serializers

from apps.destinations.serializers import DestinationSerializer
from apps.packages.models import PricingPackage


class PricingPackageSerializer(serializers.ModelSerializer):
    destination = DestinationSerializer(many=True)

    class Meta:
        model = PricingPackage
        fields = ("id", "price", "destination")
        read_only_fields = ("id",)
