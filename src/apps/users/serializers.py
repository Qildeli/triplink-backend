from django.contrib.auth import authenticate
from django.contrib.auth.models import update_last_login
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.settings import api_settings
from rest_framework_simplejwt.tokens import RefreshToken

from apps.customers.models import Customer
from apps.providers.models import Provider
from apps.users.models import User
from apps.utils.services.email import send_verification_email


class UserSerializer(serializers.ModelSerializer):
    password_confirm = serializers.CharField(
        write_only=True, help_text="Password Confirm Field"
    )

    class Meta:
        model = User
        fields = [
            "id",
            "first_name",
            "last_name",
            "email",
            "phone_code",
            "contact_number",
            "password",
            "password_confirm",
        ]

        extra_kwargs = {
            "password": {"write_only": True, "style": {"input_type": "password"}}
        }

    def validate(self, attrs):
        attrs = super().validate(attrs)

        attrs["email"] = attrs["email"].lower()
        password = attrs.get("password")
        password_confirm = attrs.get("password_confirm")

        if password != password_confirm:
            raise serializers.ValidationError(
                {"password_confirm": "Passwords are not matched!"}
            )

        return attrs


class LoginSerializer(TokenObtainPairSerializer):
    email = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get("email")
        password = attrs.get("password")

        user = authenticate(username=email, password=password)

        if not user:
            raise serializers.ValidationError("Invalid credentials")

        if not user.is_active:
            send_verification_email(user)

            raise serializers.ValidationError(
                "Your account is not active. Please, check email and activate your account."
            )

        refresh = RefreshToken.for_user(user)

        data = {
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "user_type": self.get_user_type(user),
        }

        if api_settings.UPDATE_LAST_LOGIN:
            update_last_login(None, user)

        return data

    def get_user_type(self, user):
        if hasattr(user, "customer"):
            return "customer"
        elif hasattr(user, "provider"):
            return "provider"
        elif user.is_superuser:
            return "admin"


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer for the User model that includes customer and provider information."""

    customer = serializers.SerializerMethodField()
    provider = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ("customer", "provider")

    def get_customer(self, obj):
        try:
            customer = obj.customer
            from apps.customers.serializers import CustomerSerializer

            return CustomerSerializer(customer).data
        except Customer.DoesNotExist:
            return None

    def get_provider(self, obj):
        try:
            provider = obj.provider
            from apps.providers.serializers import ProviderSerializer

            return ProviderSerializer(provider).data
        except Provider.DoesNotExist:
            return None


class PasswordForgetSerializer(serializers.Serializer):
    email = serializers.EmailField()


class PasswordResetSerializer(serializers.Serializer):
    reset_token = serializers.CharField()
    new_password = serializers.CharField(
        style={
            "input_type": "password",
        },
        write_only=True,
    )
    new_password_confirm = serializers.CharField(
        style={
            "input_type": "password",
        },
        write_only=True,
    )

    def validate(self, data):
        if data["new_password"] != data["new_password_confirm"]:
            raise serializers.ValidationError("Passwords do not match")
        validate_password(data["new_password"])
        return data


class EmailVerificationSerializer(serializers.Serializer):
    token = serializers.CharField(required=True)
