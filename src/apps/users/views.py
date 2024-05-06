from drf_spectacular.utils import extend_schema
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from apps.users.serializers import LoginSerializer


@extend_schema(tags=["Auth"])
class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer


@extend_schema(tags=["Auth"])
class RefreshTokenCustomView(TokenRefreshView):
    serializer_class = TokenRefreshView.serializer_class
