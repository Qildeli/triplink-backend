from django.urls import reverse
from rest_framework import serializers

from apps.providers.models import Provider
from apps.users.models import User
from apps.users.serializers import UserSerializer
from apps.utils.services.email import send_verification_email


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


class ProviderRegisterSerializer(ProviderSerializer):
    class Meta(ProviderSerializer.Meta):
        fields = ProviderSerializer.Meta.fields

    def create(self, validated_data):
        user_data = validated_data.pop("user")
        user_data.pop("password_confirm")

        request = self.context.get("request")

        user_instance = User.objects.create_user(
            **user_data,
            role=User.get_user_role().provider.value,
            is_active=False,
        )

        provider_instance = Provider.objects.create(user=user_instance, **validated_data)

        url = request.build_absolute_uri(reverse('verify-email'))
        send_verification_email(user_instance, url)
    
        return provider_instance
