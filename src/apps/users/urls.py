from django.urls import path

from apps.users.views import (
    LoginView,
    PasswordForgetAPIView,
    PasswordResetAPIView,
    RefreshTokenCustomView,
)

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("token/refresh/", RefreshTokenCustomView.as_view(), name="token_refresh"),
    path("password-forget/", PasswordForgetAPIView.as_view(), name="password-forget"),
    path("password-reset/", PasswordResetAPIView.as_view(), name="password-reset"),
]
