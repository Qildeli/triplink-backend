from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from apps.users.models import User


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
            "username",
            "email",
            "password",
            "password_confirm",
        ]

        extra_kwargs = {
            "password": {"write_only": True, "style": {"input_type": "password"}}
        }

    def validate(self, attrs):
        attrs = super().validate(attrs)

        username = attrs.get("username")
        if username:
            attrs["username"] = "".join([ch.lower() for ch in username])

        password = attrs.get("password")
        password_confirm = attrs.get("password_confirm")

        if password != password_confirm:
            raise serializers.ValidationError(
                {"password_confirm": "Passwords are not matched!"}
            )

        return attrs


class LoginSerializer(TokenObtainPairSerializer):
    pass
