from rest_framework import serializers
from rest_framework.relations import PrimaryKeyRelatedField

from apps.destinations.models import Destination
from apps.packages.models import PricingPackage
from apps.packages.serializers import PricingPackageSerializer
from apps.tours.models import Tour, TourImage


class TourImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = TourImage
        fields = ("id", "tour", "image")
        extra_kwargs = {"tour": {"write_only": True}}


class TourSerializer(serializers.ModelSerializer):
    image = TourImageSerializer(many=True, read_only=True)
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
            "image",
            "user",
            "pricing_package",
        )

        read_only_fields = (
            "id",
            "user",
        )

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["user"] = instance.user.id if instance.user else None
        return data

    def create(self, validated_data):
        pricing_package_data = validated_data.pop("pricing_package")
        user = self.context["request"].user
        tour = Tour.objects.create(user=user, **validated_data)

        for package_data in pricing_package_data:
            destinations_data = package_data.pop("destination")
            pricing_package = PricingPackage.objects.create(**package_data)
            for destination_data in destinations_data:
                destination = Destination.objects.create(**destination_data)
                pricing_package.destination.add(destination)
            tour.pricing_package.add(pricing_package)

        return tour
