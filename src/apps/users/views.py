import jwt
from django.contrib.auth import get_user_model
from django.http import JsonResponse
from django.urls import reverse
from drf_spectacular.utils import extend_schema
from jwt import InvalidTokenError
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from apps.users.serializers import (
    LoginSerializer,
    PasswordForgetSerializer,
    PasswordResetSerializer,
)
from apps.utils.services.email import SendEmail
from apps.utils.token import TokenVerification


@extend_schema(tags=["Auth"], methods=["GET", "POST", "OPTIONS"])
class LoginView(TokenObtainPairView):
    permission_classes = (AllowAny,)
    serializer_class = LoginSerializer

    def options(self, request, *args, **kwargs):
        response = JsonResponse(
            {"detail": "CORS preflight response", "methods": ["GET", "POST", "OPTIONS"]}
        )
        response["Allow"] = "GET, POST, OPTIONS"
        response["Content-Type"] = "application/json"
        return response


@extend_schema(tags=["Auth"])
class RefreshTokenCustomView(TokenRefreshView):
    permission_classes = (AllowAny,)
    serializer_class = TokenRefreshView.serializer_class


@extend_schema(tags=["Auth"])
class PasswordForgetAPIView(APIView):
    """
    An endpoint for user to send POST request to reset password.
    """

    serializer_class = PasswordForgetSerializer
    permission_classes = (AllowAny,)

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data.get("email")
        try:
            user = get_user_model().objects.get(email=email)
        except get_user_model().DoesNotExist:
            return Response(
                {"error": "User with this email does not exist"},
                status=status.HTTP_404_NOT_FOUND,
            )

        reset_token = TokenVerification.generate_token(
            user_id=str(user.id), typ="password_reset"
        )

        # Generate password forget url
        password_forget_url = f'{request.build_absolute_uri(reverse("password-forget"))}?token={reset_token}'

        # Send password reset email
        SendEmail.send_email(
            subject="Password Reset Request",
            message=f"Hi, click on the link to reset password:\n{password_forget_url}",
            to=[email],
        )

        return Response(
            "Password reset e-mail has been sent.",
            status=status.HTTP_200_OK,
        )


@extend_schema(tags=["Auth"])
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
        try:
            payload = TokenVerification.decode_token(reset_token)
            user_id = payload.get("user_id")
            if user_id is None:
                raise InvalidTokenError("Invalid token")

            user = get_user_model().objects.get(id=user_id)
            user.set_password(new_password)
            user.save()

        except jwt.ExpiredSignatureError:
            return Response(
                {"error": "Reset token has expired."},
                status=status.HTTP_401_UNAUTHORIZED,
            )
        except (jwt.InvalidTokenError, get_user_model().DoesNotExist):
            return Response(
                {"error": "Invalid token or user does not exist."},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        return Response(
            {"message": "Password has been reset successfully."},
            status=status.HTTP_201_CREATED,
        )
