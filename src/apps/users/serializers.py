from django.contrib.auth import authenticate
from django.contrib.auth.models import update_last_login
from rest_framework import exceptions, serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.settings import api_settings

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
    @classmethod
    def get_token(cls, user):
        data = super().get_token(user)
        if user.role == User.get_user_role().customer.value:
            data["role"] = "customer"
        elif user.role == User.get_user_role().provider.value:
            data["role"] = "provider"
        else:
            data["role"] = None
        return data

    # username_field = "email"

    def validate(self, attrs):
        email = attrs.get("email")

        credentials = {
            "email": email.lower(),
            "password": attrs.get("password"),
        }
        print(credentials)
        user = authenticate(**credentials)
        print(user)
        if user:
            # if not user.is_active:
            #     # TODO: implement send_mail method. User should get a message
            #     raise exceptions.AuthenticationFailed(
            #         "Authentication failed: Your account is not currently active. Please check your email for the activation link or contact support if you need further assistance."
            #     )

            if api_settings.UPDATE_LAST_LOGIN:
                update_last_login(None, user)

            data = {}
            refresh = self.get_token(user)

            data["refresh"] = str(refresh)
            data["access"] = str(refresh.access_token)

            return data
        else:
            raise exceptions.AuthenticationFailed('No active account found with the given credentials')
