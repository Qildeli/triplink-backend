from rest_framework import serializers

from apps.customers.models import Customer
from apps.users.models import User
from apps.users.serializers import UserSerializer


class CustomerSerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = Customer
        fields = [
            "user",
        ]


class CustomerRegisterSerializer(UserSerializer):
    def create(self, validated_data):
        validated_data.pop("password_confirm")

        user_instance = User.objects.create_user(
            **validated_data,
            role=User.get_user_role().customer.value,
            visible=True,
            is_active=True,
        )

        customer_instance = Customer.objects.create(user=user_instance)

        return customer_instance
