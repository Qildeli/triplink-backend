from rest_framework import serializers

from apps.providers.models import Provider
from apps.users.models import User
from apps.users.serializers import UserSerializer


class ProviderSerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = Provider
        fields = [
            "user",
            "company_name",
            "company_id_number",
            "launch_year",
            "address",
            "contact_number",
            "ceo",
        ]


class ProviderRegisterSerializer(UserSerializer):
    def create(self, validated_data):
        validated_data.pop("password_confirm")

        instance = User.objects.create_user(
            **validated_data,
            role=User.get_user_role().provider.value,
            visible=True,
            is_active=True,
        )

        Provider.objects.create(user=instance)

        return instance
