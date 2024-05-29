from rest_framework import serializers

from apps.customers.models import Customer
from apps.users.models import User
from apps.users.serializers import UserSerializer
from apps.utils.services.email import send_email
from apps.utils.token import TokenVerification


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

        user_instance = User.objects.create_user(
            **user_data,
            role=User.get_user_role().customer.value,
            is_active=False,
        )

        customer_instance = Customer.objects.create(user=user_instance)

        token = TokenVerification.generate_token(
            user_id=str(user_instance.id), typ="email_verification", time=60
        )

        # verification_url = f"{settings.FRONTEND_URL}/verify-email?token={token}"
        verification_url = f"http://localhost:4200/verify-email?token={token}"

        send_email(
            subject="Activate your account",
            message=f"Please click the link below to verify your email address: \n{verification_url}",
            to=[user_instance.email],
        )

        return customer_instance
