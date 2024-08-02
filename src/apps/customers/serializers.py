from rest_framework import serializers

from apps.customers.models import Customer
from apps.users.models import User
from apps.users.serializers import UserSerializer
from apps.utils.services.email import send_verification_email


class CustomerSerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = Customer
        fields = (
            "id",
            "user",
        )


class CustomerRegisterSerializer(CustomerSerializer):
    class Meta(CustomerSerializer.Meta):
        fields = CustomerSerializer.Meta.fields

    def create(self, validated_data):
        user_data = validated_data.pop("user")
        user_data.pop("password_confirm")

        user_instance = User.objects.create_user(
            **user_data,
            role=User.get_user_role().customer.value,
            is_active=False,
        )

        customer_instance = Customer.objects.create(user=user_instance)

        send_verification_email(user_instance)

        return customer_instance
