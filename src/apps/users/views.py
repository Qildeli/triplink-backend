from django.conf import settings
from django.contrib.auth import get_user_model
from drf_spectacular.utils import OpenApiParameter, extend_schema
from jwt import InvalidTokenError
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from apps.users.serializers import (
    EmailVerificationSerializer,
    LoginSerializer,
    PasswordForgetSerializer,
    PasswordResetSerializer,
)
from apps.utils.services.email import send_email
from apps.utils.token import TokenVerification


@extend_schema(tags=["auth"])
class LoginView(TokenObtainPairView):
    permission_classes = (AllowAny,)
    serializer_class = LoginSerializer


@extend_schema(tags=["auth"])
class RefreshTokenCustomView(TokenRefreshView):
    permission_classes = (AllowAny,)
    serializer_class = TokenRefreshView.serializer_class


@extend_schema(tags=["auth"])
class PasswordForgetAPIView(CreateAPIView):
    """
    An endpoint for user to send POST request to reset password.
    """

    serializer_class = PasswordForgetSerializer
    permission_classes = (AllowAny,)

    def perform_create(self, serializer):
        email = serializer.validated_data.get("email")

        try:
            user = get_user_model().objects.get(email=email)
        except get_user_model().DoesNotExist:
            raise ValidationError({"error": "User with this email does not exist"})

        reset_token = TokenVerification.generate_token(
            user_id=str(user.id), typ="password_reset"
        )

        # Generate password forget url
        password_forget_url = (
            f"{settings.FRONTEND_URL}/password-forget?token={reset_token}"
        )

        # Send password reset email
        send_email(
            subject="Password Reset Request",
            message=f"Hi, click on the link to reset password:\n{password_forget_url}",
            to=[email],
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(
            "Password reset e-mail has been sent.",
            status=status.HTTP_200_OK,
        )


@extend_schema(tags=["auth"])
class PasswordResetAPIView(APIView):
    """
    An endpoint for user to send PATCH request to make new password.
    """

    serializer_class = PasswordResetSerializer
    permission_classes = (AllowAny,)

    def patch(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        reset_token = serializer.validated_data["reset_token"]
        new_password = serializer.validated_data["new_password"]

        payload = TokenVerification.decode_token(reset_token)
        user_id = payload.get("user_id")
        if not user_id:
            raise InvalidTokenError("Invalid token")

        user = get_user_model().objects.get(id=user_id)
        user.set_password(new_password)
        user.save()

        return Response(
            {"message": "Password has been reset successfully."},
            status=status.HTTP_201_CREATED,
        )


@extend_schema(
    tags=["auth"],
    parameters=[
        OpenApiParameter(
            name="token",
            description="Verification token",
            required=True,
            type=str,
            location=OpenApiParameter.QUERY,
        ),
    ],
)
class EmailVerificationAPIView(APIView):
    """View to verify the email of a not active user using a token."""

    serializer_class = EmailVerificationSerializer
    permission_classes = (AllowAny,)

    def get(self, request):
        serializer = self.serializer_class(data=request.query_params)
        serializer.is_valid(raise_exception=True)
        token = serializer.validated_data["token"]

        payload = TokenVerification.decode_token(token)
        user_id = payload.get("user_id")
        if not user_id:
            raise InvalidTokenError("Invalid token")

        user = get_user_model().objects.get(id=user_id)
        if not user.is_active:
            user.is_active = True
            user.save()
            return Response(
                {"detail": "Email verified successfully"}, status=status.HTTP_200_OK
            )
        else:
            return Response(
                {"detail": "Email already verified"}, status=status.HTTP_200_OK
            )
