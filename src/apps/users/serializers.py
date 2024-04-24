from django.contrib.auth import authenticate
from rest_framework import serializers, exceptions
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth.models import update_last_login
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
        return data

    username_field = 'email'
    def validate(self, attrs):

        email = attrs.get("email")

        credentials = {
            'email': email.lower(),
            'password': attrs.get('password'),
        }

        try:
            credentials["request"] = self.context["request"]
        except KeyError:
            pass

        user = authenticate(**credentials)
        if not user:
            raise exceptions.AuthenticationFailed(
                self.error_messages["no_active_account"],
                "no_active_account",
            )

        if user and not user.is_active:
            # TODO: implement send_mail method. User should get a message
            raise exceptions.AuthenticationFailed('Authentication failed: Your account is not currently active. Please check your email for the activation link or contact support if you need further assistance.')

        if api_settings.UPDATE_LAST_LOGIN:
            update_last_login(None, user)

        data = {}
        refresh = self.get_token(user)

        data['refresh'] = str(refresh)
        data['access'] = str(refresh.access_token)

        return data
