from rest_framework import serializers
from rest_framework.relations import PrimaryKeyRelatedField

from apps.packages.serializers import PricingPackageSerializer
from apps.tours.models import Tour


class TourSerializer(serializers.ModelSerializer):
    user = PrimaryKeyRelatedField(read_only=True)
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
            "user",
            "pricing_package",
        )

        read_only_fields = (
            "id",
            "user",
        )

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["user"] = instance.user.id
        return data
