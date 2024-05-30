from django.urls import reverse
from rest_framework import serializers

from apps.customers.models import Customer
from apps.users.models import User
from apps.users.serializers import UserSerializer
from apps.utils.services.email import send_verification_email


class CustomerSerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = Customer
        fields = [
            "user",
        ]


class CustomerRegisterSerializer(CustomerSerializer):
    class Meta(CustomerSerializer.Meta):
        fields = CustomerSerializer.Meta.fields

    def create(self, validated_data):
        user_data = validated_data.pop("user")
        user_data.pop("password_confirm")

        request = self.context.get("request")

        user_instance = User.objects.create_user(
            **user_data,
            role=User.get_user_role().customer.value,
            is_active=False,
        )

        customer_instance = Customer.objects.create(user=user_instance)

        url = request.build_absolute_uri(reverse('verify-email'))
        send_verification_email(user_instance, url)

        return customer_instance
